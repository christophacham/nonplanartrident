from wingplates import *
def read(n):return c.Shape.importBrep(n+'.brep')
def kit(i):
 x,s,y,t=config(i)
 parts=[]
 for j in [-125,-75,0,75,125]:
  for dz in ([-19] if abs(j)==125 else [-19,19]):
   z=-551.9218+dz
   end=abs(j)==125
   d=.8 if end else 25.8+t
   length=5 if end else 30
   screw=cyl(x,y+j,z,s,1.5,d-length,d).fuse(cyl(x,y+j,z,s,2.75,d,d+3))
   parts.append(screw)
 return parts
if __name__=='__main__':
 for i in [3,2]:
  x,s,y,t=config(i)
  parts=kit(i)
  vs=c.Compound.makeCompound(parts)
  vs.exportStl('hiddenbolts%d.stl'%i,tolerance=.02,angularTolerance=.14)
  for j in range(3):
   a=read('clamp%d%d'%(i,j))
   for k in ([0,1,2,3] if i==3 else [5,6,8,9]):
    o=read('fan%d'%k).translate(((1.8 if i==3 else .8-.363001472),0,0)) if i==2 else read('fan%d'%k).translate((-.8,0,0))
    if not (bb(a)[2]<bb(o)[3] and bb(o)[2]<bb(a)[3]):continue
    q=o.intersect(a)
    print('fan/clamp',i,j,k,solids(q)[:2],flush=True)
   print('screw clamp',i,j,solids(vs.intersect(a))[:2],flush=True)
  for n in ['side50','tidySide%d'%i,'chassis645']:
   print('screws',i,n,solids(vs.intersect(read(n)))[:3],flush=True)
