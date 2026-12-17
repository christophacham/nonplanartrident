from internal import *
src=out/'70 Internal vision.step'
s=cq.importers.importStep(str(src)).solids().vals()
rec=pickle.load(open('inner.pkl','rb'))
print(len(s),all(a.isValid() for a in s),flush=True)
def b(g):
 a=g.BoundingBox()
 return np.array([[a.xmin,a.ymin,a.zmin],[a.xmax,a.ymax,a.zmax]])
for n in [477,480,485,486,488]:
 s.append(cq.Shape.importBrep(f'../.feed43/motion/corner/frame{n}.brep'));rec.append([str(n)])
s=s[:len(s)]
import functools
b=functools.lru_cache(None)(b)
box=[b(g) for g in s]
for i,g in enumerate(s):
 for j,h in enumerate(s[:i]):
  if np.min(np.minimum(box[i][1],box[j][1])-np.maximum(box[i][0],box[j][0]))<1e-5:continue
  if (q:=g.intersect(h).Volume())>1e-5:print(rec[i][0],rec[j][0],q,flush=True)
print('end')
