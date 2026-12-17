from arms import *
newtip=47.35
shift=-16.
def slim(k,variant="h"):
 g=original(k)
 # retain original rail and screw roots. Continue the bottom plane, truncate the overlength nose
 g=g.cut(box(newtip,120,-35,35,-43,12)).fuse(box(-6,newtip,-15,15,-31,-17)).clean()
 # re-cut the two cap insert pilots, extend the magnet slot on the blind side
 cuts=[along(newtip-5.2,newtip+1,y,-8.6,2.2) for y in [-10.5,10.5]]+[box(-19.5+shift,0,-POCKET,POCKET,ZLOW,ZMAG)]
 # control solid, tunnel, and ribbed variants
 rear=k==2
 if variant in ['h','m','j','u']:
  # long closed tunnel, self-supporting sides
  hw,b,h,peak,edge=(11.1,-27.6,-12.95,3.8,1.5) if variant!='j' else (12,-28.0,-12.6,4.,1.6)
  xy=[(-hw,b),(hw,b),(hw,h-hw+peak),(peak,h),(-peak,h),(-hw,h-hw+peak)]
  v=cq.Workplane("YZ",origin=(-65 if rear else -37.5,0,0)).polyline(xy).close().extrude(160).edges('|X').fillet(edge).val()
  cuts+=[v]
 if variant in ['m','j','p']:
  cuts+=[window([(7,-26.5),(16,-13.6),(24,-13.6),(37,-26.5)],3)]
 if variant in ['p']:
  cuts+=[window([(-31,-25.9),(-23,-13.6),(-16,-13.6),(-4,-25.9)],3)]
  if k==2:cuts+=[window([(-62,-24),(-55,-4.8),(-49,-4.8),(-35,-24)],3)]
 if variant in ['u']:
  cuts+=[window([(-5,-26.8),(7,-13.1),(14,-13.1),(20,-26.8)],2.4),
         window([(21,-13.1),(35,-13.1),(46,-26.8),(28,-26.8)],2.3)]
 return one(g.cut(*cuts))
def cap():
 return one(move(endcap(),-40,0,0).cut(box(-12,45.15,-8,8,-11,-4)))
def slimset(k,g):
 new=[]
 for i,(n,s,c) in enumerate(group(k)):
  if i==0:s=put(g,k);c='343840'
  if i in (1,2):
   n='Guide rod 3 x 70'
   s=put(loc(s,k).cut(box(47,110,-12,12,-12,12)),k)
  if i==3:s=put(move(bar(),shift,0,0),k)
  if i==4:s=put(cap(),k);c='f00000'
  if i in [5,6,7,8]:s=put(move(loc(s,k),-40,0,0),k)
  new.append((n,s,c))
 return new
def save_compact(name,k):
 g=slim(k,name)
 print(name,k,round(g.Volume(),1),bbox(g),flush=True)
 g.exportBrep(name+str(k)+'.brep')
 g.exportStl(name+str(k)+'.stl',.012,.09,relative=False)
if __name__=='__main__':
 for name in sys.argv[1:]:
  for k in [0,2,1]:save_compact(name,k)
