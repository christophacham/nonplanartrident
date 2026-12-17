from core import *
def post_relief(g):
 # A 0.62 mm/mm draft above the straight guide trench clears the swept Ø10 mm posts.
 rims=[]
 for z,d in [(1.2,0.),(16.,9.25)]:
  a,b=-20.6-d,38.+d
  w=cq.Workplane('XY',origin=((a+b)/2,0,z)).rect(b-a,19.4+2*d).val()
  rims.append(w.fillet2D(3.,w.Vertices()))
 return one(g.cut(cq.Solid.makeLoft(rims,ruled=True)))
def chords(g,r,style):
 cuts=[]
 # Track the outsides of the load map, joining the two edges of the high flange.
 for sign in (-1,1):
  if r and sign==-1:
   a,b=(-61,-17.3),(-21,-14.8)
  elif r:a,b=(-61,15.55),(-21,14.85)
  else:a,b=(-39.5,sign*15.75),(-21.,sign*14.85)
  cuts.append(line(a,b,1.38,-29.2,16))
 if r:cuts += [line((-80.8,-11.),(-74.,-6.5),1.5,-29.2,16),line((-110.8,-26.7),(-101.2,-26.7),1.4,3.,16)]
 else:cuts += [line((-76.3,.35),(-70.,-4.25),1.5,-29.2,16)]
 if style in ['F','G','H']:
  # Add the paired upper diagonals and spread loads with two bulkheads under the guides.
  if not r:
   cuts.extend([line((-69.3,-4.45),(-55.5,-14.0),1.34,-22.6,16),
                line((-46.7,8.75),(-35.,13.1),1.46,-29.2,16)])
  else:cuts.extend([line((-87.,-18.),(-81.,-21.),1.4,-29.2,16),
                   line((-95.,-8.65),(-95.,6.45),1.5,-29.2,16)])
 return one(g.cut(*cuts))
def draft(g):
 return post_relief(g)
def strong(name,r):
 g=cq.Shape.importBrep(f'blank{2*int(r)}.brep')
 g=draft(g)
 v=tunnel(r,w=12.2,b=-28.95,h=-12.65,c=4.6)
 for x,t,a in [(27.,2.5,0),(-9.,1.8,12)]+([(18.,2.15,-14)] if name!='E' else []):v=v.cut(brace(x,t,a,7.3))
 g=one(g.cut(v,*highcells(r,outer=12.85,inner=8.1)))
 g=network(g,r,name)
 return chords(g,r,name)
if __name__=='__main__':
 for name in sys.argv[1:]:make(name,strong)
