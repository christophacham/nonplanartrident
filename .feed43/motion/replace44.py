from cad44 import *
import cad44
Y=(0,1,0);Z=(0,0,1)
def cylinder(x,y,z,r,h,d=Z):return cq.Solid.makeCylinder(r,h,(x,y,z),d)
def block(x0,y0,z0,x1,y1,z1,f=0,orient='|Z'):
 w=cq.Workplane('XY',origin=(x0,y0,z0)).box(x1-x0,y1-y0,z1-z0,centered=False)
 if f:w=w.edges(orient).fillet(f)
 return w.val()
def nozzle():
 x=.00022;y=.00006
 # Recreate the two analytic nozzle blends at their measured heights.
 t0=-.6397993116
 neck=cq.Workplane('XZ').moveTo(.30,t0).lineTo(.69116,t0).threePointArc((.74185,t0+.0138),(.77858,-.5884)).lineTo(1.5,.7102).lineTo(1.5,1.9602).threePointArc((1.52929,2.03091),(1.60,2.0602)).lineTo(2.33,2.0602).lineTo(2.33,3.05).lineTo(.2,3.05).lineTo(.2,-.5397993116).threePointArc((.22929,-.61051),(.30,t0)).close().revolve(360,(0,0),(0,1)).val().translate((x,y,0))
 hot=block(-8.45,-6.34,2.67,8.45,6.34,13.5,1.35)
 stem=cylinder(x,y,13,2.48,20)
 tab=block(-8.99,9.41,13.18,8.99,15.4,43.06,1.9,'|Y')
 top=block(-8.295,-10.36,32.26,8.295,9.65,45.36,.42,'|Y')
 for j in range(6):
  top=top.cut(block(-8.40,-10.61,33.25+2.04*j,8.4,-2.4,34.29+2.04*j))
 top=top.fuse(cylinder(x,y,31.4,3.2,16.92),tab)
 for xx in [-5.25,5.25]:top=top.cut(cylinder(xx,8.8,16.35,1.64,7.5,Y))
 a=neck.fuse(hot,stem,top).cut(cylinder(x,y,3.15,1.03,46)).clean()
 return a.translate(tuple(A))
def neb():
 body=block(-18,-7.95,94,18,15.75,135.1,3.4,'|Y')
 body=body.fuse(cylinder(0,-8.45,114.38,15.26,.69,Y),cylinder(0,-10,114.38,10.68,1.7,Y))
 mot=cq.Workplane('XY').polyline([(0,15.55),(18.1,15.55),(17.5,22.68),(17.5,24.35),(18,24.35),(18,28.15),(17.5,28.35),(17.5,36.93),(17.3,37.1),(17.5,37.25),(17.5,40.35),(18,40.55),(18,44.65),(17.8,44.85),(0,44.85)]).close().revolve(360,(0,0),(0,1)).val().translate((0.,0,114.38))
 body=body.fuse(mot,cylinder(0,0,134.67,6.6,2.09),cylinder(0,0,135,3,3.48),cylinder(0,0,138.26,5,1.30005))
 a=body.cut(cylinder(0,0,93.8,1.20,47),cylinder(0,0,134.66867275,2,5.18))
 for xx in (-13.66,13.66):
  for zz in (98.34,130.85):
   a=a.cut(cylinder(xx,-8.1,zz,1.34,5,Y),cylinder(xx,-8.14,zz,2.39,1.59,Y))
 return a.clean().translate(tuple(A))
old=cad44.bodies
def replace():
 for j,(n,g,c) in enumerate(old()):
  if j==34:n='Bambu nozzle - measured tip and fit body';g=nozzle()
  if j==37:n='Nebula - collet and fit body';g=neb()
  if j in [34,37]:
   print('new',n,g.isValid(),g.Volume(),len(g.Solids()),g.BoundingBox().zmin,flush=True);assert g.isValid() and len(g.Solids())==1
  yield n,g,c
if __name__=='__main__':
 import inspect
 cad44.bodies=replace
 exec(inspect.getsource(cad44.save).replace("file=folder/","file=folder/'clean'/").replace('enumerate(bodies())','enumerate(replace())'))
 save()
