from cut import *
import json,itertools
out=root/'outputs/DownDraft18'
out.mkdir(exist_ok=True)
codes='BDCR'
names=dict(zip(codes,['Bambu','Dragon HF','Chube Compact','Rapido UHF']))
mount=dict(zip(codes,['stock42','stock42','mC','mR']))
height=dict(zip(codes,[45.5,45.5,47.2,62.5]))
soc=dict(zip(codes,['stock56','dh0','ch1','rh26']))
noz=dict(zip(codes,['bbody','dh9','ch3','rh20']))
hot=dict(zip(codes,[['bbody','stock56'],['dh'+str(i) for i in [9,10,0,1,2,3,4,5,8,11,12]],['ch'+str(i) for i in range(14)],['rhshell0','rhshell1']+['rh'+str(i) for i in [3,4,6,8,9,10,14,16,17,18,19,20,21,26]]]))
fixed=['../flush','duct33','duct34','../s-1','../s1']+['../upper'+str(i) for i in range(6)]+['stock'+str(i) for i in [1,*range(4,13),*range(16,31),32,33,34,40,*range(43,53),55]]
fast={'B':['stock13','stock14','stock15'],'D':['sD'],'C':['sC'],'R':['sR']}
def mat4(dx=0,dz=0):return tm.transformations.translation_matrix([dx,0,dz])
def shape(k):return rd(k)
def msh(k):
 f={'../flush':'../clean17','bbody':'../g55'}.get(k,k)+'.stl'
 if not Path(f).exists():
  g=shape(k)
  g.exportStl(f,tolerance=.012,angularTolerance=.16,relative=False)
 m=tm.load(f)
 if m.volume<0:m.invert()
 return m
def screws(k):
 z=height[k]+5;x=8/np.sqrt(2)
 a,b,h,d=(1.5,2.75,3,2.5) if k=='C' else (1.25,2.25,2.5,2)
 S=cq.Solid.makeCylinder(a,8,(0,0,z-8)).fuse(cq.Solid.makeCylinder(b,h,(0,0,z)))
 S=S.cut(cq.Workplane('XY',origin=(0,0,z+h*.45)).polygon(6,d/np.cos(np.pi/6)).extrude(h).val())
 return cq.Compound.makeCompound([S.translate((i*x,j*x,0)) for i,j in itertools.product([1,-1],repeat=2)])
def prepare():
 g=alt(55);g=cq.Shape.cast(g.wrapped.Reversed()) if g.Volume()<0 else g
 outg('bbody',g,False)
 for i,k in [(29,'C'),(28,'R')]:outg('m'+k,tr(rd('dd'+str(i)),195.00063261,-158.90028064,210.90574685))
 for k in 'DCR':outg('s'+k,screws(k))
 for i in fixed+fast['B']+['stock42']:
  print('cache',i,limits(msh(i)),flush=True)
if __name__=='__main__':prepare()
