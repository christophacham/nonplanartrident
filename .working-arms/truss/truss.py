from ribset import *
def towers(r):
 # Bands bracket both the rail bolt holes and nut. Opposed diagonals distribute the two load paths.
 if r:
  return [((-99.7,-27.),(-88.,-27.)),((-95.8,-22.7),(-92.8,-10.85)),((-88.6,-22.),(-76.5,-12.8)),
          ((-93.,7.3),(-87.,12.5)),((-76.5,12.3),(-70.4,6.1)),((-70.,-7.9),(-70.,1.2)),
          ((-84.,-15.),(-91.,-10.8)),((-67.,-15.6),(-60.,-11.8))]
 return [((-72.,1.),(-66.,9.)),((-62.,11.5),(-52.,14.)),
         ((-51.,-16.2),(-43.55,-11.35)),((-42.8,-7.),(-42.8,5.)),
         ((-66.7,-2.),(-64.4,-7.3)),((-54.,8.),(-45.6,6.7)),((-56.,-17.25),(-60.3,-12.6))]
def diagonal(g,r,mode):
 c=[]
 for i,(a,b) in enumerate(towers(r)):
  c.append(line(a,b,1.55,-29.2,16))
 if r:
  c.extend(line(a,b,1.65,-11,16) for a,b in [((-62.,-7.),(-54.,7.7)),((-50.,7.4),(-41.,-7.6))])
 c.append(line((-31,-6.3),(-26.,6.75),1.9,-4.45,16))
 # Z-separated cells thicken the skins in the high strain upper and lower chords.
 if mode in ('C','D','E','F'):
  if not r:
   bot=[((-71.8,-1.8),(-53.8,-14.6)),((-64.,7.),(-49.5,9.)),((-49.,-13.2),(-45.9,7.))]
   top=[((-72.,-1.9),(-54.,-14.7)),((-67.8,4.),(-52.,9.5)),((-44.,-14.5),(-35.5,10.4))]
  else:
   bot=[((-111.,-24.7),(-100.,-25.)),((-91.6,-21.),(-72.5,-9.)),((-72.2,-15.6),(-69.75,10.7))]
   top=[((-111.,-24.6),(-99.,-24.6)),((-92.,-20.5),(-74.,-7.5)),((-96.,-13.),(-96.,4.5)),((-83.,10.7),(-68.,15.))]
  for a,b in bot:c.append(line(a,b,1.4,-29.15,-25.1))
  for a,b in top:c.append(line(a,b,1.5,5.0,16))
 return one(g.cut(*c))
def shaped(name,r):
 g=cq.Shape.importBrep(f'blank{2*int(r)}.brep')
 g=trim(g,r,[(24.7,2.6,-12),(-6.,1.8,11)])
 return diagonal(g,r,name)
if __name__=='__main__':
 for name in sys.argv[1:]:make(name,shaped)
