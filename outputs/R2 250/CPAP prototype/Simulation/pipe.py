from pathlib import Path
import sys, numpy as np,shutil,math
case=sys.argv[1];q=float(sys.argv[2]);delta=float(sys.argv[3]);s=int(sys.argv[4])
root=Path(case);root.mkdir(exist_ok=True)
for k in ['0','system']:
 shutil.copytree(Path('M110')/k,root/k,dirs_exist_ok=True)
for n in ['constant/transportProperties','constant/turbulenceProperties']:
 (root/'constant').mkdir(exist_ok=True)
 shutil.copy(Path('M110')/n,root/n)
d=root/'constant/polyMesh';d.mkdir(exist_ok=True)
# Uniform 5 degree annular sector with axial symmetry. X axis is the tube axis.
length=.706466
angle=math.radians(2.5)
nwave=162
nx=nwave*s;nr=16 if s<=10 else 24
r=.0075
xs=np.linspace(0,length,nx+1);rads=r+delta/2000*(1-np.cos(nwave*2*np.pi*xs/length))
def header(cls,n):return 'FoamFile\n{ version 2.0; format ascii; class '+cls+'; object '+n+'; }\n'
def write(n,cl,items): (d/n).write_text(header(cl,n)+str(len(items))+'\n(\n'+'\n'.join(items)+'\n)\n')
pts=[];f=[];ow=[];ne=[];bd={k:[] for k in ('inlet','outlet','walls','front','back')}
def p(i,j,k):return (nr*2+1)*i+(j*2+k-1 if j else 0)
for x,rt in zip(xs,rads):
 pts.append('(%.11g 0 0)'%x)
 for j in range(1,nr+1):
  rad=rt*j/nr
  for m in [-1,1]:pts.append('(%.12g %.12g %.12g)'%(x,rad*np.cos(angle),m*rad*np.sin(angle)))
def face(*vs):
 t=list(dict.fromkeys(vs));return str(len(t))+'('+' '.join(map(str,t))+')'
for i in range(nx):
 for j in range(nr):
  cell=i*nr+j;a,b,c,e,f1,g,h,l=[p(i+x,j+y,z) for x,y,z in [(0,0,0),(1,0,0),(1,1,0),(0,1,0),(0,0,1),(1,0,1),(1,1,1),(0,1,1)]]
  if i==0:bd['inlet'].append((cell,face(a,f1,l,e)))
  if i==nx-1:bd['outlet'].append((cell,face(b,c,h,g)))
  if j==nr-1:bd['walls'].append((cell,face(e,l,h,c)))
  else:
   f.append(face(e,l,h,c));ow.append(cell);ne.append(cell+1)
  if i<nx-1:
   f.append(face(b,c,h,g));ow.append(cell);ne.append(cell+nr)
  bd['front'].append((cell,face(a,e,c,b)));bd['back'].append((cell,face(f1,g,h,l)))
boundary=[]
for k,arr in bd.items():
 boundary.append('%s {type %s; nFaces %d; startFace %d;}'%(k,('wall' if k=='walls' else 'wedge' if k in ('front','back') else 'patch'),len(arr),len(ow)))
 for owner,ff in arr:ow.append(owner);f.append(ff)
write('points','vectorField',pts);write('faces','faceList',f);write('boundary','polyBoundaryMesh',boundary);write('owner','labelList',list(map(str,ow)));write('neighbour','labelList',list(map(str,ne)))
vel=q/6e4/(np.pi*r*r);k=1.5*(.07*vel)**2;om=vel*70
for var in ['p','U','omega','k','nut']:
 u=var=='U';val=('(%g 0 0)'%vel if u else '%g'%{'k':k,'omega':om,'nut':0,'p':0}[var])
 dim='0 1 -1' if u else {'p':'0 2 -2','k':'0 2 -2','omega':'0 0 -1','nut':'0 2 -1'}[var]
 base=header('volVectorField' if u else 'volScalarField',var)+'dimensions ['+dim+' 0 0 0 0];\ninternalField uniform '+val+';\nboundaryField\n{\n'
 fixed='type fixedValue; value uniform '+val+';';grad='type zeroGradient;'
 wall='type '+{'omega':'omegaWallFunction','nut':'nutkWallFunction','k':'kqRWallFunction','p':'zeroGradient','U':'noSlip'}[var]+';'
 if var in ['k','nut','omega']:wall+=' value uniform '+val+';'
 inb=grad if var=='p' else fixed
 outb=fixed if var=='p' else grad
 if var=='nut':inb=outb='type calculated; value uniform 0;'
 (root/'0'/var).write_text(base+'inlet { '+inb+' }\noutlet { '+outb+' }\nwalls { '+wall+' }\nfront { type wedge; }\nback { type wedge; }\n}\n')
p=root/'system/fvSchemes';p.write_text(p.read_text().replace('uncorrected','limited 0.5'))
p=root/'system/fvSolution';p.write_text(p.read_text().replace('nNonOrthogonalCorrectors 0','nNonOrthogonalCorrectors 1'))
np.savez(root/'data.npz',q=q,delta=delta,vel=vel,x=xs,r=rads,nr=nr)
print(case,vel,delta,nx*nr)
