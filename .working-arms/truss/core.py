from model import *
def branches(r):
 # Internal planar slots leave continuous triangular webs from the base to the upper chord.
 if r:
  return [((-99.,-27.),(-86.5,-27.)),((-96.2,-23.0),(-92.4,-10.8)),
   ((-88.5,-22.8),(-76.5,-12.8)),((-93.,7.3),(-86.4,12.5)),((-76.5,12.3),(-70.4,6.1)),
   ((-69.35,-8.3),(-69.35,1.65)),((-85.2,-15.6),(-91.,-10.6)),
   ((-85.5,-21.7),(-73.2,-21.7)),((-92.75,-7.85),(-93.6,-2.7)),((-81.2,-22.8),(-75.,-17.8))]
 return [((-72.,1.25),(-65.7,9.)),((-62.,11.85),(-51.,14.)),
         ((-51.,-16.2),(-43.55,-11.35)),((-42.8,-7.),(-42.8,5.)),
         ((-66.7,-2.),(-64.4,-7.3)),((-54.,8.95),(-46.25,6.95)),
         ((-55.,-17.6),(-50.4,-18.)),((-66.,-9.65),(-61.5,-13.0))]
def network(g,r,style):
 cuts=[]
 for j,(a,b) in enumerate(branches(r)):
  if r and j==9:continue
  if not r and j==7:continue
  cuts.append(line(a,b,1.5,-29.2,16))
 # Over the roof and magnet housing
 if r:
  cuts.extend([line(a,b,1.7,-11.,16) for a,b in [((-62.,-7.4),(-54.3,7.7)),((-50.4,7.9),(-41.,-7.8)),((-61.,-10.3),(-44.,-10.3))]])
 cuts.append(line((-30.0,-6.55),(-26.,6.65),1.95,-4.45,16))
 # Short crosswise webs close the lower flange directly under the load paths.
 if r:
  bot=[((-110.,-25.),(-102.,-25.)),((-65.2,-16.),(-55.,-15.8))]
 else:bot=[((-85.,6.6),(-76.7,.9)),((-63.,6.),(-55.,6.55))]
 for a,b in bot:cuts.append(line(a,b,1.6,-29.2,-22.6))
 return one(g.cut(*cuts))
def build(name,r):
 g=cq.Shape.importBrep(f'blank{2*int(r)}.brep')
 v=tunnel(r,w=12.35,b=-28.7,h=-12.85,c=4.4)
 for x,t,a in [(26.3,2.75,0),(-4.,1.8,15)]:v=v.cut(brace(x,t,a))
 g=one(g.cut(v,*highcells(r,outer=12.65,inner=8.05)))
 return network(g,r,name)
if __name__=='__main__':
 for name in sys.argv[1:]:make(name,build)
