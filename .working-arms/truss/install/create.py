from pathlib import Path
import re,numpy as np, cadquery as cq
root=Path('../../../outputs/R2 250')
z=root/'Four-wall truss arms'
src=z/'R2 truss lift - level.step'
out=Path('20 R2 magnetic lift.step')
a=src.read_text().replace("R2 truss lift - level","20 R2 magnetic lift")
out.write_text(a)
def bbox(s):
 b=s.BoundingBox();return np.array([b.xmin,b.ymin,b.zmin,b.xmax,b.ymax,b.zmax])
def listing(f):
 if f.suffix=='.brep':solids=cq.Shape.importBrep(str(f)).Solids()
 else:solids=cq.importers.importStep(str(f)).val().Solids()
 return solids
if __name__=='__main__':
 arr=listing(out)
 assert len(arr)==109 and all(g.isValid() for g in arr)
 groups=[[],[],[],[]]
 for i,s in enumerate(arr):
  b=bbox(s);lo,hi=b[:3],b[3:];mid=(hi+lo)/2
  j=2 if mid[1]>180 else 0 if mid[0]<-195 else 1
  if hi[2]>-320 or (abs(lo[2]+346)<.1 and abs(hi[2]+335)<.1):j=3
  groups[j].append(i)
  s.exportBrep(f'lift{i}.brep')
 print(groups,flush=True)
 assert groups==[list(range(16+31*j,47+31*j))for j in range(3)]+[list(range(16))]
 for i in (0,5,10,11,16,17,20,47,78,108):print(i+1,np.round(bbox(arr[i]),4),round(arr[i].Volume(),2))
