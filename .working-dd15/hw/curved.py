from pathlib import Path
import cadquery as cq,os,sys,pickle,trimesh as tm,numpy as np
source=Path(os.environ['ROOT'])/'outputs/R2 250'
for tag in sys.argv[1:]:
 file=next(source.glob('Curved front/*.step'))
 print(tag,file,flush=True)
 a=cq.Assembly.load(str(file))
 shapes=[]
 for i,(g,n,loc,c) in enumerate(a):
  s=g.moved(loc)
  b=s.BoundingBox()
  bounds=np.array([b.xmin,b.ymin,b.zmin,b.xmax,b.ymax,b.zmax])
  color='' if c is None else ''.join('%02x'%round(x*255) for x in c.toTuple()[:3])
  print(i,n,color,bounds.round(2).tolist(),file=open(tag+'.txt','a'))
  if max(bounds[3:]-bounds[:3])<5:continue
  v,f=s.tessellate(.125,.37)
  if len(f)>0:
   m=tm.Trimesh(np.array([p.toTuple() for p in v]),np.array(f))
   shapes.append((i,n,color,bounds,m))
 with open(tag+'.pkl','wb') as out:pickle.dump(shapes,out)
 print(len(shapes),sum(len(m.faces) for _,_,_,_,m in shapes),flush=True)
