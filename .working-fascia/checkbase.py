from geom import *
def region(shape):
 x,X,y,Y,z,Z=bb(shape)
 return  X>-370 and x<-20 and y<20 and z<-518
for n in [56,50,53,52,'panels',10]:
 if n==10 and not Path('10.brep').exists():break
 if n=='panels': sol=c.Shape.importBrep(str(p/'Source/references/panels.brep')).Solids()
 else: sol=load(n)
 near=[]
 for i,u in enumerate(sol):
  if not region(u):continue
  if n==10 or n=='panels':show(i,u)
  near.append(u)
  if n!=52: 
   v=s.intersect(u)
   if v.Volume()>0.0001: print(f'overlap {n} {i}',v.Volume(),*bb(v))
 c.Compound.makeCompound(near).exportBrep(f'near{n}.brep')
