from stay import *
from route import active
from forks import overlap
import alt2
import traceback
def test(g):
 print(g.isValid(),g.Volume(),bb(g))
 for n,c,m,l,s in list(oldgroups('lift'))+[(n,c,m,'wire',sh) for n,sh,c,m in active() if m=='bed']:
  if n.endswith(('025','115','116','118','119')):continue
  if n.endswith(('114','117')):continue
  mn,mx=bb(g);a,b=bb(s)
  if (mn<b).all() and (mx>a).all():
   x=overlap(s,g)
   if x>.0001:print('hit',n,x)
for method in [alt2.compact2]:
 try:
  g=method()
  eds=[ed for ed in g.Edges() if abs(ed.Center().x+212)<1e-4 and abs(ed.Center().z+315.55)<.001 and ed.Length()>6]
  print('edges',len(eds));s=cq.Workplane(obj=g).newObject(eds).fillet(1.15).val()
  test(s)
 except:traceback.print_exc()
