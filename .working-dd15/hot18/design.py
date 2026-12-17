from cfg import *
from functools import lru_cache
zref={'B':-.6397993,'D':0,'C':0,'R':0};xref={'B':.0002,'D':.035602,'C':0,'R':0}
X={k:102*(i-1.5) for i,k in enumerate(codes)}
tier=-91
res=json.loads(Path('res.json').read_text())
angles={k:res[k][0][0] for k in codes}
gold='c8994b';silver='9aa9b7';dark='293340';foam='374354';ink='202835';cadblue='476782';brass='c39650';sage='518885';purple='737fa5';aqua='209c8a'
def col(i):
 if i=='../flush':return 'd5613b'
 if i.startswith('duct'):return '3d4a5b'
 if i in ['stock32','stock33','stock34','stock40',*soc.values()]:return ink
 if i in ['stock17',*fast['B'],'../upper2','../upper5']:return gold
 if i in ['stock1','stock10']:return purple
 if i in ['stock43','stock50']:return 'a7432e'
 if i in ['stock19','stock45']:return cadblue
 if i=='stock55':return sage
 if i in mount.values():return '44667f'
 if i in ['bbody','dh9','ch2','rhshell1']:return 'a7967c' if i=='bbody' else '94a3ae'
 if i in ['ch3','rh20','rh18','dh10','rhshell0']:return brass
 if i in ['rh14','dh12','ch4','ch5']:return 'a87754'
 return silver
lab={'../flush':'V17 - rounded wave cover','duct33':'DD13 - left duct - display mesh','duct34':'DD13 - right duct - display mesh','../s-1':'M3x40 lower left','../s1':'M3x40 lower right','stock42':'DRGN - 45.50','mC':'CHBC - 47.20','mR':'D.UHF - 62.50','sR':'Rapido - M2.5x8 x4','sC':'Chube - M3x8 x4','sD':'Dragon - M2.5x8 x4','bbody':'V17 Bambu hotend','dh9':'Dragon HF - direct mount','ch2':'Compact - integration body','ch3':'Compact - nozzle','rhshell0':'Rapido - heater envelope','rhshell1':'Rapido - heatsink envelope','rh20':'Rapido - nozzle','rh18':'Rapido - extension'}
lab.update({'stock'+str(i):s for i,s in {1:'PCB bracket',10:'V17 StealthChanger backplate',17:'Extruder spacer',19:'Extruder base',32:'2510 fan frame - low',33:'2510 impeller',34:'4010 right blower',40:'4010 left blower',43:'Cutter lever',45:'Cutter carrier',55:'Nebula extruder'}.items()})
for i in range(6):lab['../upper'+str(i)]=['M3x25 upper','M3x6 vertical','M3 cover insert'][i%3]+(' left' if i<3 else ' right')
for k in codes:lab[soc[k]]=names[k]+' - silicone sock'
def label(i):
 if i in lab:return lab[i]
 if i.startswith('stock'):return 'V17 - hardware '+i[5:]
 return i.upper()+' - detail'
def vert(n):
 slope=np.tan(np.radians(angles[n]));h=(38-.75)*slope
 def rod(start,end):
  a=cq.Vector(*start);v=cq.Vector(*end)-a
  return cq.Solid.makeCylinder(.29,v.Length,a,v.normalized())
 ss=[cq.Solid.makeTorus(38,.29,(0,0,h))]
 for p in np.deg2rad([0,60,120,180,240,300]):
  c,s=np.cos(p),np.sin(p);ss.append(rod([.75*c,.75*s,0],[38*c,38*s,h]))
 return cq.Compound.makeCompound(ss)
@lru_cache(None)
def part(i):
 if i.startswith('cone'):return vert(i[-1])
 if i=='bbody':return max(rd('bbodyfix').Solids(),key=lambda x:x.Volume())
 if i=='mC':return rd('dd29shift')
 if i.startswith('dh'):return rd(i).rotate((0,0,0),(0,0,1),180)
 if i.startswith('rhshell') and Path(i+'healed.brep').exists():return rd(i+'healed')
 return rd(i)
@lru_cache(None)
def view(i):
 if i.startswith('cone'):return mm(vert(i[-1]),.02,.18)
 m=msh(i)
 if i.startswith('dh'):m.apply_transform(tm.transformations.rotation_matrix(np.pi,[0,0,1]))
 return m
def group(k):return fixed+[mount[k]]+fast[k]+hot[k]
def display(i):return aqua if i.startswith('cone') else col(i)
def co(c):return cq.Color(*[(int(c[j:j+2],16)/255) for j in (0,2,4)])
def add(a,i,dx=0,dz=0,desc=None):
 a.add(part(i),name=desc or label(i),color=co(display(i)),loc=cq.Location(cq.Vector(dx,0,dz)))
if __name__=='__main__':
 main=cq.Assembly(name='00 DD18 - Four hotends')
 row=cq.Assembly(name='05 Nozzle alignment - guides only')
 for j,k in enumerate(codes):
  print(k,flush=True)
  a=cq.Assembly(name='0%d DD18 - '%(j+1)+names[k])
  for i in group(k):add(a,i)
  main.add(a,loc=cq.Location(cq.Vector(X[k],0,0)))
  for i in hot[k]:add(row,i,X[k]-xref[k],-zref[k])
  add(row,'cone'+k,X[k],0,'Guide - %s - %.2f deg'%(names[k],angles[k]))
 main.add(row,loc=cq.Location(cq.Vector(0,0,tier)))
 print('export',flush=True)
 main.export(str(out/'00 DD18 - Four hotends.step'),write_pcurves=False)
 print('done',flush=True)
