from holder import *
from base import export,mesh,overlap,reference,moved,rod
from check import wrap,dist,fcl,scene
import trimesh as tm
import os
root=Path(os.environ['R'])
# Reference the same M5 fasteners as the V20 bed and put them in G's opposite slot.
def old(n):
 return cq.Shape.importBrep(str(root/'T-frame/Source'/f'r{n}.brep')).translate((.0003,0,-61.65))
def hardware(y):
 dy=y-270.38841283
 b=old(6474).translate((0,dy,0)).mirror('YZ',(-195,0,0))
 n=old(7319).translate((0,dy,0)).mirror('YZ',(-195,0,0))
 return finish(b),finish(n.cut(shaft(-193,-184,y,-305,2.52)))
def conn(y):
 # Conservative outer housing dimensions 18.8 x 18.6 x 8.4. Port and lever details are visual.
 g=slab(2.45,21.05,y-9.4,y+9.4,2.30,10.70,.53,'X')
 g=cq.Workplane(obj=g).faces('>X').edges().fillet(.26).val()
 for i in (-5.6,0,5.6):
  c=y+i
  g=g.cut(slab(7.42,22,c-2.57,c+2.57,9.65,11.8,.46))
  g=g.cut(slab(15.55,22,c-2.18,c+2.18,3.56,8.15,.8,'X'))
  g=g.cut(slab(3.45,6.75,c-1.68,c+1.68,10.42,12,.52))
 yield '221-413 housing',finish(g),'bbc6ce'
 for i in [-5.6,0,5.6]:
  c=y+i
  h=slab(7.55,20.92,c-2.41,c+2.41,9.65,10.69,.62)
  h=cq.Workplane(obj=h).faces('>Z').edges().fillet(.24).val()
  yield 'Lever',finish(h),'ff840c'
def parts():
 yield 'Three 221-413 rail carrier',world(holder()),'323232'
 for y in centers:
  for n,g,c in conn(y):yield n,world(g),c
 for y in [yc-43,yc+43]:
  a,b=hardware(y)
  yield 'M5 x 10 BHCS',a,'525b63'
  yield 'M5 T nut',b,'8995a2'
def placed():
 r,o,h=reference(2)
 return [(n,moved(g,r,o),c)for n,g,c in parts()]
if __name__=='__main__':
 pp=list(parts())
 export(pp,'28 WAGO 3 port holder',out/'28 WAGO 3 port holder.step')
 for i,(n,g,c) in enumerate(pp):
  for j,(_,q,_) in enumerate(pp[:i]):
   ov=overlap(g,q)
   if ov>.001:print('self clash',i,j,ov)
  print(i,n,np.round(g.BoundingBox().center.toTuple(),3),flush=True)
 gg=cq.importers.importStep(str(root/'T-frame/T frame - level.step')).val().Solids()
 G=cq.Compound.makeCompound([g for n,g,c in pp])
 for i,g in enumerate(gg):
  b=g.BoundingBox()
  if b.xmax<-195 or b.xmin>-160 or b.ymax<170 or b.ymin>281 or b.zmax<-317 or b.zmin>-290:continue
  print('T frame',i,round(overlap(G,g),4),round(G.distance(g),4),flush=True)
