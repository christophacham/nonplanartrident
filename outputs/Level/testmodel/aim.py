"""Trident 250 • side cooling, mm. Local x inward, y along rail, z above rail.
All housing geometry is built here. The external fan is used only for fit checks
and the assembled STEP. Run with CadQuery 2.8 from this directory.
"""
import cadquery as cq,math,sys,time,os
from pathlib import Path
import numpy as np
N=12
offset=[0, 2.05, 4.23, 5.73, 6.26, 6.15, 5.5, 4.55, 3.45, 2.39, 1.5, 0.95, 0]
YC=181.0
START=-9.
BASE=-2.4
TOP=300.0
PORT=113.4
FANZ=191.
FRAME=(-46.,0.,46.)
HOLES=[(5.-52.376,191.-7.6),(5.-52.376,191.-112.4),(5.+52.376,191.-112.4)]
O=(0,0,0)
def bounds(s):
 b=s.BoundingBox();return np.round([b.xmin,b.xmax,b.ymin,b.ymax,b.zmin,b.zmax],4)
def one(s):
 assert len(s.Solids())==1 and s.isValid(),(len(s.Solids()),s.isValid())
 return s.Solids()[0]
def box(x0,x1,y0,y1,z0,z1):return cq.Solid.makeBox(x1-x0,y1-y0,z1-z0,(x0,y0,z0))
def vertical(y,z0,z1,r):return cq.Solid.makeCylinder(r,z1-z0,(0,y,z0))
def axial(y,z,x0,x1,r):return cq.Solid.makeCylinder(r,x1-x0,(x0,y,z),(1,0,0))
def yz(pts,a,b,r=0):
 g=cq.Workplane('YZ',origin=(a,0,0)).polyline(pts).close().extrude(b-a)
 return (g.edges('|X').fillet(r) if r else g).val()
def xz(pts,half=150):return cq.Workplane('XZ').polyline(pts).close().extrude(half,both=True).val()
def pair(s):return [s,s.mirror('XZ')]
def housing():
 # foot, four rising pillars and an open service bay
 base=cq.Workplane(obj=box(START,9.4,-70,70,0,5.4)).edges('|Z and >X').fillet(3.5).val()
 frame=box(START,31.4,-70,70,4,193)
 frame=frame.cut(xz([(8.9,2),(36,2),(36,33),(8.9,5.4)])).fuse(base).clean()
 # full-depth openings above three screw positions
 holes=[yz([(-18,4.9),(18,4.9),(27,52),(14.8,65),(-14.8,65),(-27,52)],-12,35,3)]
 holes+=pair(yz([(23,3),(64,3),(64,58),(60,65),(48,65),(33,50)],-12,35,3))
 # taper the two inner struts with depth
 frame=frame.cut(*holes)
 # restore straight, flat shelf over all bolt pads. Keep the screw heads accessible.
 frame=frame.fuse(base).clean()
 frame=frame.cut(*[vertical(y,-1,8,1.85) for y in FRAME],*[vertical(y,3.,8,3.5) for y in FRAME])
 # Fan bay. Slot mouths allow leads to exit without de-pinning a connector.
 frame=frame.cut(box(BASE,40,-66.2,66.2,70.2,200))
 slot=cq.Workplane('XZ').moveTo(34,81).lineTo(5,81).threePointArc((0,86),(5,91)).lineTo(34,91).close().extrude(74,both=True).val()
 frame=frame.cut(slot)
 # A relief pocket behind the fan leaves a 2.8 mm continuous back skin.
 pocket=yz([(-61,102),(-29,74),(29,74),(61,102),(61,160),(29,188),(-29,188),(-61,160)],-6.2,-2,7)
 frame=frame.cut(pocket)
 # bevel the two long edges of the bay and the stand
 edges=[e for e in frame.Edges() if abs(e.Center().x-31.4)<.01 and abs(abs(e.Center().y)-70)<.01 and e.Length()>10]
 frame=frame.chamfer(1.7,None,[e for e in edges if e.Center().z<80])
 # leave a flat face on each side for the installed blower
 for y,z in HOLES:
  frame=frame.cut(axial(y,z,-8.5,-2.,2.05),cq.Solid.makeCone(2.05,2.42,.5,(-2.9,y,z),(1,0,0)))
 return frame.clean()
def top():
 # Twin shoulders and a raised, continuous outlet lip.
 half=[(70,191.8),(70,198),(116,263),(116,TOP)]
 p=yz(half+[(-u,v) for u,v in half[::-1]],START,31.4)
 for z,r in [(198,16),(263,20),(TOP,5.0)]:
  edges=[e for e in p.Edges() if abs(e.Center().z-z)<.001 and e.Length()>39 and abs(e.Center().x-11.2)<.01]
  p=p.fillet(r,edges)
 # raised fascia on the exit starts under the turn, self-supporting in print orientation
 lip=xz([(29,280.4),(31.4,280.4),(34.,283.4),(34.,TOP),(29.,TOP)])
 p=p.fuse(lip.intersect(p.translate((4,0,0)))).clean()
 # shadow line follows the lower edge of the raised lip
 p=p.cut(xz([(31.5,272.4),(30.6,273.3),(30.6,274.7),(31.5,275.6),(36,275.6),(36,272.4)]))
 # Three shallow chevrons at the center of the crown
 v=yz([(-15,241),(-15,245.4),(0,237.9),(15,245.4),(15,241),(0,233.5)],30.5,33,.85)
 p=p.cut(*[v.translate((0,0,t)) for t in [-9,0,9]])
 # Symmetric decorative flutes on the fascia
 for i in range(3):
  y=56.-i*8.2
  flute=yz([(y,212),(y+4,212),(y+37,259),(y+33,259)],30.4,32,1.28)
  p=p.cut(*pair(flute))
 return p.clean()
def bend():
 # air path viewed from the end. Back radius 24, inner lip radius 8, then 14.5 mm of straight channel.
 return (cq.Workplane('XZ').moveTo(-.50,190).lineTo(-.50,195).lineTo(-6.5,213)
 .lineTo(-6.5,273.6).threePointArc((.52943725,290.57056275),(17.5,297.6))
 .lineTo(37,297.6).lineTo(37,290.6).lineTo(19.5,290.6)
 .threePointArc((13.84314575,288.25685425),(11.5,282.6)).lineTo(11.5,245.4).lineTo(27.9,229).lineTo(27.9,190).close().extrude(125,both=True).val())
# z, progress across expanding width, vane thickness, bridge relief. The last few
# mm over each passage reduce the bridge width without narrowing the exit slots.
stations=[(190,0,.0,0),(195,0,.0,0),(199,.028,1.14,0),(206,.111,1.87,0),(217,.278,2.07,.45),(245,.707,2.07,2.85),(256,.856,1.98,3.65),(264,.943,1.7,4.22),(270,.986,1.5,4.48),(275,1.,1.4,4.6),(282.6,1.,1.4,4.6),(290.6,1.,1.4,0),(300,1.,1.4,0)]
def section(j,x,q):
 sides=[]
 for k in (j,j+1):
  coords=[]
  for z,f,t,b in stations:
   l=6.3*(1-f)-PORT*f;h=63.7*(1-f)+PORT*f
   y=l+(h-l)*(k/N+.17*k/N*(1.-k/N)*(1.-f))+offset[k]*(1-f)
   # thin, solid leading edges start just above the gasket
   if 0<k<N:y+= (1 if k==j else -1)*(max(.83,t)*.5+b*q)
   else:y+=(1 if k==j else -1)*b*q
   coords.append((x,y,z))
  sides.append(coords)
 return cq.Wire.makePolygon(sides[0]+sides[1][::-1],close=True)
def tunnel(j):
 # Straight channels through the first layers, then a printable sloped return on each vane.
 a=cq.Solid.makeLoft([section(j,x,f) for x,f in [(-11,0),(4.5,0),(11.5,1),(38,1)]],ruled=True)
 return a.clean()
def build():
 p=one(housing().fuse(top()).clean())
 print('outer',p.Volume(),bounds(p),len(p.Faces()),flush=True)
 b=bend()
 holes=[]
 for j in range(N):
  g=tunnel(j)
  h=one(g.intersect(b).clean())
  print('port',j,len(h.Faces()),bounds(h),flush=True)
  holes.append(h)
 p=p.cut(*holes).clean()
 print('ports cut',p.isValid(),len(p.Solids()),len(p.Faces()),flush=True)
 # The inlet divider tips meet the gasket plane and support the first roof line.
 p=p.clean()
 return one(p)
def fan():
 fname=Path('../../Dual Part Cooling/GDSTIME GDB1232 - Drawing Reference.step')
 if not fname.is_file():fname=Path('GDSTIME GDB1232 - Drawing Reference.step')
 return one(cq.importers.importStep(str(fname)).val()).rotate(O,(1,0,0),-90).translate((BASE,-55,FANZ))
def installed(s,k):
 if k:s=s.rotate(O,(0,0,1),180)
 return s.translate((390*k,YC,0))
def onshape(s,k):
 return installed(s,k).translate((-390,0,-500)).rotate(O,(1,0,0),90)
def printed(s):
 # part back down. Long side on print X, positive Y along the blower.
 return s.rotate(O,(0,1,0),-90).translate((TOP,116,9))
if __name__=='__main__':
 p=build()
 print('body',bounds(p),p.Volume(),len(p.Faces()))
 p.exportBrep('twin.brep')
