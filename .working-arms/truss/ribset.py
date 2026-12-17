from model import *
def vertical(r):
 # V-shaped diaphragms around lead screw and the rail return
 if r:
  return [((-99.,-26.),(-87.,-26.)),((-96.,-22.),(-92.2,-10.8)),((-87.,-21.),(-76.,-12.4)),
          ((-93.,7.5),(-87.,11.8)),((-76.,11.8),(-70.6,6.0)),((-71.,-7.),(-70.,0.))]
 return [((-72.,1.6),(-66.,8.5)),((-62.,10.),(-53.,13.4)),((-51.,-15.7),(-43.,-11.)),
         ((-43.,-6.),(-43.,4.)),((-66.7,-2.),(-64.,-7.3))]
def cells(g,r,depth=0):
 slots=[]
 for a,b in vertical(r):
  slots.append(line(a,b,1.55,-29.15,8.6 if depth==0 else depth))
 # Standing webs above the magnet and the rear bridge
 if r:
  slots.extend([line(a,b,1.85,-11.,16) for a,b in [((-60,-6),(-52.,7.)),((-47.,7.),(-39.5,-6.0))]])
 # above the magnet pocket, preserve its roof
 slots.append(line((-30.,-6.5),(-26.,6.5),2.0,-4.45,16))
 return one(g.cut(*slots))
def candidate(name,r):
 g=cq.Shape.importBrep(f'blank{2*r}.brep')
 g=trim(g,r,[(26.,2.45,0),(-6.,1.8,0)])
 if name!='A':g=cells(g,r)
 return g
if __name__=='__main__':
 for name in sys.argv[1:]:make(name,candidate)
