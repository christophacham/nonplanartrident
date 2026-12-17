from compact import *
def flare(x0,y0,x1,y1,sign=1):
 # long folded flanges blend into the 30 mm central span
 def chord(x,d):
  outer=sign
  face=[(12.5,-31),(d,-31),(d,-26.9),(d-4.0,-22.9),(d-4.0,-4.1),(d,-.1),(d,3.6),(12.5,3.6)]
  return cq.Workplane('YZ',origin=(x,0,0)).polyline([(y*outer,z) for y,z in face]).close().val()
 # limit the setback to avoid self-intersections
 def section(x,d):
  face=[(11,-31),(d,-31),(d,-26.8),(d-3.5,-23.3),(d-3.5,-4.2),(d,-.7),(d,3.6),(11,3.6)]
  return cq.Workplane('YZ',origin=(x,0,0)).polyline([(y*sign,z) for y,z in face]).close().val()
 return cq.Solid.makeLoft([section(x0,y0),section(x1,y1)],ruled=True)
def shaped(k,name):
 mirror=k==1
 if mirror:return one(shaped(0,name).mirror('XZ'))
 # Consolidate the four envelopes. Extend rod capture from x=38 through the cap.
 g=slim(k,'h')
 nose=move(original(k),-40,0,0).intersect(box(38,newtip+1,-16,16,-15,7))
 # same subtracted material at lip and outer face, avoid unintended slivers at bore step
 g=g.cut(box(38,50,-16,16,-11.8,7)).fuse(nose).clean()
 # provide the M3 pilots only in the shortened nose
 if name!='b':
  # soften the abrupt transition to the front and rear mounts
  if k==0: neg=flare(-53.5,21.3,17.0,14.9,-1)
  else:neg=flare(-79.0,23.7,9.0,14.9,-1)
  pos=flare(-59 if k==0 else -76,18.6,14.0,14.9,1)
  def small_end(q,sign):
   return q.cut(window([(-150,-40),(-150,12),(-76,12),(-76,-40)],0)) if False else q
  # round the short edges where each flange begins 
  if k==0: pos=pos.cut(cq.Workplane('XY',origin=(0,0,-40)).polyline([(-64,10),(-64,30),(-40,30),(-59,11)]).close().extrude(50).val())
  else: pos=pos.cut(cq.Workplane('XY',origin=(0,0,-40)).polyline([(-80,10),(-80,30),(-57,30),(-76,11)]).close().extrude(50).val())
  g=one(g.fuse(neg,pos))
 if name in ['v','x']:
  g=one(g.cut(window([(12,-26.8),(22,-13.6),(31,-13.6),(42,-26.8)],3.0)))
 if name in ['x','y']:
  g=one(g.cut(window([(39.8,-31.1),(47.45,-23.45),(53,-23.45),(53,-33),(39.8,-33)],0)))
 return g
if __name__=='__main__':
 for name in sys.argv[1:]:
  for k in [0,2,1]:
   g=shaped(k,name)
   print(name,k,round(g.Volume(),1),bbox(g),flush=True)
   g.exportBrep(name+str(k)+'.brep')
   g.exportStl(name+str(k)+'.stl',.012,.09,relative=False)
