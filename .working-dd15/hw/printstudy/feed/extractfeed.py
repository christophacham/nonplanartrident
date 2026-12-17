import os,cadquery as cq,numpy as np,trimesh as tm,pickle
from pathlib import Path
r2=Path(os.environ['R2'])
def export(file,tag):
 data=[]
 ass=cq.Assembly.load(str(file))
 for i,(g,n,loc,c) in enumerate(ass):
  s=g.moved(loc);b=s.BoundingBox()
  bounds=np.array([b.xmin,b.ymin,b.zmin,b.xmax,b.ymax,b.zmax])
  color='' if c is None else ''.join('%02x'%round(x*255) for x in c.toTuple()[:3])
  if tag in ['skirt','pair','cpap','line']:s.exportBrep(tag+str(i)+'.brep')
  v,f=s.tessellate(.04,.20)
  if len(f)==0:continue
  m=tm.Trimesh(np.array([p.toTuple() for p in v]),np.array(f))
  data.append((i,n,color,bounds,m))
  print(tag,i,n.split('/')[-1],color,bounds.round(2).tolist(),len(m.faces),flush=True)
 with open(tag+'.pkl','wb') as out:pickle.dump(data,out)
for file,tag in [('Integrated CPAP/35*.step','cpap'),('Nonplanar ducts/12032*.step','pair'),('Flat side skirts/*.step','skirt'),('CPAP prototype/42*.step','line'),('53*.step','bay'),('54*.stl','other')]:
 if tag=='other':continue
 export(next(r2.glob(file)),tag)
