import nozzle74 as n
from fit import *
import cadquery as cq
def geocache():
 meshes={}
 for k in ['31_1','31_2','31_6','32_0','31_54','31_55','31_3','31_7']:
  b=cq.Shape.importBrep('../../.working-cpap/'+k+'.brep')
  meshes[k]=b
  if k in ('31_3','31_7'):fan[k]=tm.Trimesh(*n.tess(b))
 return meshes
def verify():
 geo=geocache();a=list(n.parts())
 cm={k:cmap(fixed|d)for k,d in [('A',air),('B',fan)]};cm['Aair']=cmap(air);cm['Bair']=cmap(fan);cm['sock']=cmap({'sock':fixed['31_54']})
 for i,(k,g,c) in enumerate(a):
  assert g.isValid()and len(g.Solids())==1,(k,g.isValid(),len(g.Solids()))
  q=tm.Trimesh(*n.tess(g));bb=n.bb(g)
  if not q.is_volume:print(k,'broken',len(q.split()))
  if i<10:print(k,'margin',margin(q),{s:round(float(cc.min_distance_single(q)),3)for s,cc in cm.items()},flush=True)
  for name,b in list(geo.items())+[(name,b)for name,b,_ in a[:i]]:
   if (np.minimum(bb[1],n.bb(b)[1])-np.maximum(bb[0],n.bb(b)[0])).min()<.0001:continue
   t=g.intersect(b)
   if t.Volume()>.00001:print('CLASH',k,name,t.Volume(),n.bb(t).flatten().round(3),flush=True)
 print('done')
if __name__=='__main__':verify()
