from pathlib import Path
import os,sys,pickle
import numpy as np,trimesh as tm,cadquery as cq
R2=Path(os.environ['R2'])
def bbox(s):
 b=s.BoundingBox();return np.round([b.xmin,b.ymin,b.zmin,b.xmax,b.ymax,b.zmax],4)
def mesh(g):
 a,b=g.tessellate(.02,.11);return np.array([v.toTuple()for v in a]),np.array(b)
p=Path('corner')
def prep():
 d=cq.Shape.importBrep('../../.working-arms/truss/install/frame.brep').Solids()
 M=pickle.load(open('../../.working-dd15/hw/10.pkl','rb'))
 b=np.stack([bbox(i)for i in d]);np.save(p/'bb.npy',b)
 for i,n,c,box,m in M:
  if (157<=i<=271 or 287<=i<=292 or 334<=i<=346 or 470<=i<=488 or 0<=i<=156 or i in [272,273,282,349,360,668]) and (box[4]>250 or 157<=i<347 or i in [478,479,480,481,485,486,487,488]):
   ds=np.max(abs(b-box),axis=1)
   j=int(ds.argmin())
   print(i,j,round(ds[j],3),n.split('/')[-1],b[j],flush=True)
   if ds[j]<.35:d[j].exportBrep(str(p/f'frame{i}.brep'))
if __name__=='__main__':prep()
