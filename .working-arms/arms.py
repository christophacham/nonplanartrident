from view import *
import sys
def original(k):
 return cq.Shape.importBrep(f'o{k}.brep')
def window(pts,R=2.5):
 w=cq.Workplane("XZ").polyline(pts).close().extrude(37,both=True)
 return w.edges('|Y').fillet(R).val() if R else w.val()
def version(name,k):
 g=original(k)
 if name=='o':return g
 if name in ['a','b','c','d']:
  # Sharp level underside built on the flange plane
  fill=box(-7,TIP,-15,15,-31,-15.8)
  g=g.fuse(fill).clean()
  cuts=[]
  if k==2:
   cuts+=[window([(-69,-26),(-67,-13),(-56,-1.0),(-49,-1.0),(-36,-26)],3)]
  cuts+=[window([(-39,-26.8),(-36,-18.6),(-26,-10),(-23,-12.8),(-11,-12.8),(-21,-26.8)],2.4)] if False else []
  for j,x in enumerate([-24,6,36,66]):
   if name in ['a','c']:cuts+=[window([(x-15,-27),(x-5,-13),(x+5,-13),(x+15,-27)],2.5)]
   else:cuts+=[window([(x-15.5,-27),(x-6,-13),(x+8,-13),(x+16,-27)],2.25)]
  if name in ['c','d']:
   xy=[(-10.8,-33),(-10.8,-20),(-4,-13.2),(4,-13.2),(10.8,-20),(10.8,-33)]
   v=cq.Workplane("YZ",origin=(-39 if k<2 else -66,0,0)).polyline(xy).close().extrude(166).val()
   cuts+=[v]
  return one(g.cut(*cuts))
 if name in ['s','t']:
  sign=-1 if k==1 else 1
  g=g.cut(box(-135,100,*((15,50) if sign==1 else (-50,-15)),-45,20))
  cuts=[]
  if k==2:
   cuts+=[window([(-69,-26),(-66,-1),(-49,-1),(-36,-26)],3.5)]
  for xy in [
   [(-42,-26),(-31,-7.5),(-16,-26)],
   [(-25,-13),(-12,-26.8),(2,-13)],
   [(-6,-26.5),(8,-13),(25,-21.5)],
   [(16,-12.8),(33,-21),(58,-12.8)]]:
   cuts+=[window(xy,2.4)]
  return one(g.cut(*cuts))
def save(name,k):
 g=version(name,k)
 print(name,k,round(g.Volume(),1),bbox(g),flush=True)
 g.exportBrep(name+str(k)+'.brep')
 g.exportStl(name+str(k)+'.stl',.012,.09,relative=False)
if __name__=='__main__':
 for a in sys.argv[1:]:
  for k in [0,2,1]:save(a,k)
