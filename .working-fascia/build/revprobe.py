from flushside import *
def rot(o):return o.rotate((-195,195,0),(-195,195,1),180)
def solids(s):
 return [(bb(k),round(k.Volume(),3)) for k in s.Solids()]
def readParts():
 return c.importers.importStep('../../outputs/R2 250/Curved front/R2 curved front - five parts.step').val().Solids()
def save():
 rear=get(51).Solids()[1]
 rear.exportBrep('oldRear.brep')
 print('rear',bb(rear),rear.Volume(),rear.isValid(),flush=True)
 for j,o in enumerate(readParts()):
  if o.Volume()>80000: continue
  name=('L' if o.Center().x>-195 else 'R')+('pad' if o.Volume()<6000 else 'foot')
  v=rot(o);print(name,bb(v),v.Volume(),flush=True)
  v.exportBrep('rev'+name+'.brep')
  other=c.Shape.importBrep('realS'+name[0]+'.brep')
  for q in [rear,other]:
   k=v.intersect(q);print('gap',v.distance(q),'hits',solids(k)[:6],flush=True)
if __name__=='__main__':save()
