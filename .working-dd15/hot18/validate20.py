from catalog20 import *
def bounds(g):
 from OCP.Bnd import Bnd_Box
 from OCP.BRepBndLib import BRepBndLib
 b=Bnd_Box();BRepBndLib.AddOptimal_s(g.wrapped,b,False,False)
 v=b.Get();return np.array(v)
for k in sys.argv[1]:
 c=shape20(mounted(k))
 for i in ids20[k]:
  t=shape20(i)
  if mesh20(i).bounds[1,2]<seat[k]-.03:continue
  try:
   q=c.intersect(t,tol=.000003)
   print(k,i,'mount',round(q.Volume(),6),len(q.Solids()),len(t.Solids()),[box(u).round(4).tolist() for u in q.Solids() if u.Volume()>.002][:2],flush=True)
  except Exception as e:print('FAIL',k,i,str(e)[:56])
for h in [0,6,20]:
 t=rd('v20/front'+str(h)) if h else rd('../flush')
 for j in ['stock32','stock33']:
  u=tr(rd(j),z=h)
  q=t.intersect(u,tol=.000003)
  print('Fan',h,j,q.Volume(),[box(v).round(3).tolist() for v in q.Solids() if v.Volume()>.001][:2],flush=True)
