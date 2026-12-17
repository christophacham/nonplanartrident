from generate import *
D=2.4
holes=[(-47.376,52.4),(-47.376,-52.4),(57.376,-52.4)]
pts=[(53.5,59.8),(63,50.3),(63,36),(52,19),(52,-19),(64,-37),(64,-59.8)]
corners=pts+[(-x,y) for x,y in pts[::-1]]
def cover():
 a=cq.Workplane('YZ',origin=(-360.2,181,-369)).polyline(corners).close().extrude(D)
 a=a.edges('|X').fillet(6.5)
 a=a.cut(cq.Solid.makeCylinder(41,5,(-361,181,-368.9),(1,0,0)))
 a=a.faces('>X').edges().chamfer(.8)
 for y,z in holes:a=a.cut(cq.Solid.makeCylinder(1.8,5,(-361,181+y,-369+z),(1,0,0)))
 return a.val()
def screw(y,z):
 st=-360.2+D
 sg=cq.Workplane('XY').polyline([(-40,0),(-40,1.3),(-39.8,1.5),(0,1.5),(0,2.85),(.25,2.85)]).threePointArc((1.11,2.37),(1.65,1.55)).lineTo(1.65,0).close().revolve(360,(0,0),(1,0))
 return sg.cut(cq.Workplane('YZ',origin=(.6,0,0)).polygon(6,2.31).extrude(2)).val().translate((st,181+y,-369+z))
if __name__=='__main__':
 s=cover();v=read('../flow/liveleft');f=cq.importers.importStep(str(next(Path('../flow').glob('*Left*GDSTIME.step')))).val().Solids()[0]
 print(s.isValid(),s.Volume(),bounds(s),s.distance(v),s.intersect(v).Volume(),s.intersect(f).Volume())
 print('screw',[(bounds(screw(*p)),screw(*p).isValid())for p in holes])
 s.exportBrep('first.brep')
 s.exportStl('first.stl',.006,.085,relative=False)
 cq.Compound.makeCompound([screw(*p) for p in holes]).exportStl('firstscrew.stl',.006,.085,relative=False)
