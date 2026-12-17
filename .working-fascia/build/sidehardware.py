from readbay import *
from flank import *
def sethw(i,xf):
 numbers=[int(l.split()[0]) for l in Path('readhardware.log').read_text().splitlines()]
 for k in numbers:
  g=c.Shape.importBrep(f'fan{k}.brep')
  if (g.Center().x < -200)!=(i==2):continue
  yield k,g.translate((xf if i==2 or k>200 else 0,0,0))
def check(i):
 o,x,s,y,z,shift=calc(i)
 solid=c.Shape.importBrep(('testSL' if i==2 else 'seatSR')+'.brep')
 parts=dict(sethw(i,shift))
 for j,p in parts.items():
  a=p.intersect(solid)
  print(i,j,'collision V',round(a.Volume(),6) if a.Solids() else 0,'distance',round(p.distance(solid),5),flush=True)
 ids=[8,6] if i==2 else [1,2]
 rots=[9,5] if i==2 else [0,3]
 for j in rots:
  print('blade shortest',parts[j].distance(solid))
 for o in get(50).Solids():
  if (bb(o)[0]<-359 if i==2 else bb(o)[1]>-32):
   for j in ids:
    print('deck',i,j,parts[j].distance(o),flush=True)
if __name__=='__main__':check(2);check(3)
