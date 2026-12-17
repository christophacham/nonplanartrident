from flushside import *
from centerweave import cuts
from pathlib import Path
def wire(lp):return c.Wire.makePolygon([(a,b,0) for a,b in lp],close=True)
def newhex(which):
 side=which!=4
 a1=195 if side else -247.9
 a2=195 if which==2 else 195.375 if which==3 else -247.9
 if side:
  profile=[(-157.15,-521.65),(157.15,-521.65),(157.15,-531.75),(162.75,-535.0),(162.75,-554.8),(157.15,-558.15),(157.15,-580.45),(-157.15,-580.45),(-157.15,-558.15),(-162.75,-554.8),(-162.75,-535.0),(-157.15,-531.75)]
 else:profile=[(-31.25,-521.65),(31.25,-521.65),(31.25,-580.45),(-31.25,-580.45)]
 hexes=[]
 radius=2.75
 for n in range(-6,4):
  b=-544.9554+n*np.sqrt(3)/2*6.25+.76
  for k in range(-26,27):
   u=(k+(n%2)*.5)*6.25
   if abs(u)>(159.4 if -552<b<-538 and side else 154.2 if side else 28.2):continue
   if side and min((u-a)**2+(b-z)**2 for a in [-62.5,-12.5,12.5,62.5] for z in [-526.9218,-576.9218])<6.65**2: continue
   h=radius/np.sqrt(3)
   hexes.append(wire([(a2+u+aa,b+bb) for aa,bb in [(0,2*h),(-radius,h),(-radius,-h),(0,-2*h),(radius,-h),(radius,h)]]))
 sheet=c.Solid.extrudeLinear(wire([(a+a2,b) for a,b in profile]),hexes,(0,0,.8))
 print('lattice',which,len(hexes),sheet.isValid(),sheet.Volume(),flush=True)
 if side:
  sheet=sheet.rotate((0,0,0),(1,1,1),120).translate((-380.8 if which==2 else -10.000599709,0,0))
  x=-380 if which==2 else -10.000599709
  for y in [-62.5,-12.5,12.5,62.5]:
   for z in [-526.9218,-576.9218]:
    pass
  # Four holes per fan, clear the skirt's existing material beneath the contact ring.
  tools=[c.Solid.makeCylinder(3.35,4,(x-2,y+a2,z),(1,0,0)) for y in [-62.5,-12.5,12.5,62.5] for z in [-526.9218,-576.9218]]
  sheet=sheet.cut(*tools)
 else:sheet=sheet.rotate((0,0,0),(1,0,0),90).translate((0,380.8,0))
 return sheet
def convert(i):
 g=newhex(i)
 sheet=[g] if i!=4 else [g,g.translate((105.8,0,0))]
 for j,t in enumerate(sheet):
  t.exportBrep('inset%d%d.brep'%(i,j))
  t.exportStl('inset%d%d.stl'%(i,j),tolerance=.02,angularTolerance=.14,relative=False)
 a=c.Shape.importBrep({2:'realSL.brep',3:'realSR.brep',4:'endsRev.brep'}[i])
 print('start booleans',i,bb(g),flush=True)
 u=a.fuse(*sheet)
 print('fuse',i,u.isValid(),len(u.Solids()),len(u.Faces()),u.Volume(),flush=True)
 u.exportBrep('inset%d.brep'%i)
 if u.isValid() and len(u.Solids())==1:export(u,'inset%d'%i)
if __name__=='__main__':convert(int(sys.argv[1]))
