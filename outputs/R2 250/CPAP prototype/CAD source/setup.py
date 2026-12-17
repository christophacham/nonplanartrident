import cadquery as cq,numpy as np, trimesh as tm,pickle,sys,os
from pathlib import Path
from OCP.BRepAdaptor import BRepAdaptor_Surface as SF
root=Path('..').resolve()
old=root/'.working-dd15'
out=root/'Regenerated'
out.mkdir(exist_ok=True)
origin=np.array([-195.004,153.251,-204.809])
def bounds(g):
 b=g.BoundingBox()
 return np.round([b.xmin,b.ymin,b.zmin,b.xmax,b.ymax,b.zmax],3)
def save(g,k):g.exportBrep(str(k)+'.brep')
def read(k):return cq.Shape.importBrep(str(k)+'.brep')
def mesh(g):
 v,f=g.tessellate(.04,.22);return tm.Trimesh(np.array([t.toTuple() for t in v]),np.array(f))
def cyls(g,mi=1.2,ma=100):
 seen=set()
 for f in g.Faces():
  if f.geomType()!='CYLINDER':continue
  c=SF(f.wrapped).Cylinder();r=c.Radius();d=np.array(c.Axis().Direction().Coord())
  pt=np.array(c.Location().Coord());bb=bounds(f)
  if mi<=r<=ma and max(bb[3:]-bb[:3])>=mi:
   center=pt+(np.dot(d,(bb[:3]+bb[3:])/2-pt))*d
   val=str(np.round(np.r_[r,center,d,abs(bb[3:]-bb[:3])@abs(d)],3))
   if val not in seen: print(val);seen.add(val)
def hw(k):return [t for t in pickle.load(open(old/f'hw/{k}.pkl','rb'))]
def config():
 for tag in ['41','32','31']:
  d=root/'outputs/R2 250'
  if tag!='41':d=d/'DownDraft Bambu'
  f=next(d.glob(tag+'*.step'))
  ss=cq.importers.importStep(str(f)).val().Solids()
  for i,s in enumerate(ss):
   if tag!='41':s=s.translate(tuple(-origin))
   save(s,tag+'_'+str(i));print(tag,i,bounds(s),round(s.Volume(),2),flush=True)
def extractS():
 a=cq.Assembly.load(str(root/'FYSETC StealthChanger/output/FNPSToolhead.step'))
 print('loaded',flush=True)
 for i,(g,n,loc,c) in enumerate(a):
  if 'sht' in n.lower():
   s=g.moved(loc);print(i,n,bounds(s),len(s.Solids()),flush=True);save(s,'sht'+str(i))
if __name__=='__main__':
 if sys.argv[1]=='s':extractS()
 else:config()
