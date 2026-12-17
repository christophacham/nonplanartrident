from pathlib import Path
import os,sys,math,csv,pickle
import cadquery as cq,numpy as np,trimesh as tm
from OCP.BRepAdaptor import BRepAdaptor_Surface as SF
from OCP.Bnd import Bnd_Box
from OCP.BRepBndLib import BRepBndLib as BL
base=Path(__file__).resolve().parent; root=base.parent;dd=root/'.working-dd15/hot18';cp=root/'.working-cpap';o=root/'outputs/R2 250';dest=o/'Fixed DownDraft ALPS';dest.mkdir(exist_ok=True)
org=np.array([-195.004,153.251,-204.809])
def rd(p):return cq.Shape.importBrep(str(p)+'.brep')
def box(s):
 b=Bnd_Box();BL.AddOptimal_s(s.wrapped,b,False,False)
 return np.array(b.Get()).round(4)
def mesh(s):
 v,f=s.tessellate(.025,.17);return tm.Trimesh([q.toTuple()for q in v],f)
def dim(k,s,n=''): print(k,n,*box(s).round(2),round(s.Volume()),flush=True)
def cy(s,axis=1,mini=1,ma=99,span=1):
 a=set()
 for f in s.Faces():
  if f.geomType()!='CYLINDER':continue
  c=SF(f.wrapped).Cylinder();d=np.array(c.Axis().Direction().Coord());r=c.Radius()
  if abs(d[axis])<.9999 or not mini<=r<=ma:continue
  p=np.delete(c.Location().Coord(),axis);b=box(f)[[axis,axis+3]]
  if b[1]-b[0]<span:continue
  a.add(tuple(float(q) for q in np.r_[p,2*r,b].round(3)))
 for row in sorted(a):print(*row)
def decompose(name,p,shift=(0,0,0)):
 a=cq.Assembly.load(str(p),importType='STEP')
 data=[]
 for j,(s,n,l,c) in enumerate(a):
  g=s.moved(l).translate(tuple(shift))
  n=n.split('/')[-1]
  dim(j,g,n[:54]);g.exportBrep(f'{name}{j}.brep')
  data.append([n,bytes(round(i*255) for i in c.toTuple()[:3]).hex() if c else '566974'])
 pickle.dump(data,open(name+'.pkl','wb'))
if __name__=='__main__':
 name=sys.argv[1]
 if name=='ch':decompose('ch','chariot.step')
 if name=='dd':decompose('dd',next((o/'Integrated CPAP').glob('35*.step')),-org)
 if name=='orig':
  for tag in [31,32]:
   for i in range(110):
    p=cp/f'{tag}_{i}'
    if not Path(str(p)+'.brep').exists():break
    dim(str(tag)+'_'+str(i),rd(p))
