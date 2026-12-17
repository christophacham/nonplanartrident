import os,numpy as np, cadquery as cq, trimesh as tm,sys
from pathlib import Path
root=Path(os.environ['ROOT'])
def box(g):
 b=g.BoundingBox();return np.array([b.xmin,b.xmax,b.ymin,b.ymax,b.zmin,b.zmax])
def save(k,i,g):
 g.exportBrep(k+str(i)+'.brep')
 print(k,i,box(g).round(3),round(g.Volume(),2),g.isValid(),flush=True)
if __name__=='__main__':
 for k in sys.argv[1:]:
  a=cq.importers.importStep(k+'.step').val()
  print(k,len(a.Solids()),box(a),flush=True)
  for i,g in enumerate(a.Solids()):
   b=box(g);ext=b[1::2]-b[::2]
   if k=='dd' and not (np.any(np.abs(ext-51.135)<.6) or np.any(np.abs(ext-61)<.03)):continue
   save(k,i,g)
