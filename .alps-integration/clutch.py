from local import *
from receiver import drive
from functools import lru_cache
def hexkey(z):return cq.Workplane('XZ',origin=(-5,24.50+z,87)).polygon(6,8.55).extrude(8.97).edges('<Y').chamfer(.41).val()
def drive_slide(s=0):
 a=Group()
 tube=CY(-5,18.65,87,5.45,12.70)
 guide=cq.Workplane('XZ',origin=(-5,24.82,87)).polygon(6,8.72).extrude(6.4).val()
 tube=tube.cut(guide).cut(CY(-5,24.50,87,4.80,7.0))
 a.put('Hex follower sleeve',steel,tube)
 a.put('Captive axial key',gold,hexkey(s).fuse(CY(-5,24.50+s,87,4.64,1.0)).clean())
 a.put('Splined drive interface proxy',dark,CY(-5,31.35,87,5.45,.8))
 wire=.50; h=5.85-s-wire
 path=cq.Wire.makeHelix(h/5.5,h,2.99,center=(-5,25.50+s+wire/2,87),dir=(0,1,0))
 pl=cq.Plane(origin=path.startPoint(),normal=path.Edges()[0].tangentAt(0))
 coil=cq.Workplane(pl).circle(wire/2).sweep(path,isFrenet=True).val()
 a.put('Spring envelope 0.5 wire',silver,coil)
 return a
def export():
 from collect import assemble
 a=drive_slide()
 title='71C - sprung drive key'
 for n,c,g in a.cad:print(n,g.isValid(),len(g.Solids()),bounds(g))
 p=out/(title+'.step')
 assemble(title,a).export(str(p))
 q=cq.importers.importStep(str(p)).val()
 print(q.isValid(),len(q.Solids()),flush=True)
def validate():
 from itertools import combinations
 from cartridge import drive_case
 from receiver import mount
 car=drive_case();dog=next(b for n,c,b in car.cad if 'Drive dog' in n)
 receiver=drive()
 rest=[(n,b) for n,c,b in receiver.cad if 'Floating' not in n]+[('Receiver',mount().cad[-1][2])]
 results=[]
 for delta in [0.,.5,1,1.5,2.1]:
  g=drive_slide(delta)
  for i,(n,c,b) in enumerate(g.cad):
   for k,t in rest+[(v,q)for v,_,q in g.cad[:i]]:
    v=b.intersect(t).Volume()
    if v>.00001:print('Hit',delta,n,'to',k,v,flush=True)
   if n.startswith('Captive'):
    for ang in [0,2,4,4.5,5,10,15,20,25,30]:
     solid=b.rotate((-5,0,87),(-5,1,87),ang)
     results.append((delta,ang,solid.distance(dog),solid.intersect(dog).Volume()))
 print('fully retracted minimum gap',min(r[2] for r in results if r[0]==2.1))
 print('seated',results[:6])
 with open(out/'Axial key check.csv','w')as f:
  w=csv.writer(f);w.writerow(['Key setback mm','Initial phase error deg','Gap to cartridge drive mm','Overlapping volume mm3']);w.writerows(results)
if __name__=='__main__':export();validate()
