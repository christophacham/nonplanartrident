from prod import *
from build import export
def part(g,n,axis=None,rot=0):
 assert g.isValid() and len(g.Solids())==1
 g.exportStep(str(project/'Parts'/(n+'.step')))
 if axis:g=g.rotate((0,0,0),axis,rot)
 g=g.translate(tuple(-bounds(g)[:3]))
 f=project/'Parts'/(n+'.stl')
 g.exportStl(str(f),tolerance=.009,angularTolerance=.1,relative=False)
 m=tm.load(f)
 print(n,len(m.split()),m.is_volume,m.extents)
 assert m.is_volume and len(m.split())==1
if __name__=='__main__':
 (project/'Parts').mkdir(exist_ok=True)
 export(poseC(13),mount_name,offset)
 export(poseC(0),'Printed C - deployed reference',offset)
 part(body(True),'01 Post bracket - three M3 seats',Y,-90)
 part(rock(True),'02 Rocker - pin clamp M2',X,90)
 part(adapter(True),'03 Horn adapter - follower M2',X,-90)
 # Print only small fit pieces first. Same horn socket as final drive, plus insert pilot holes.
 coupon=box((0,0,0),(23,12,6.6),1.8)
 coupon=coupon.cut(cyl((6,6,1.95),Z,2.20,6),cyl((17,6,3.2),Z,1.6,6),cyl((17,6,-1),Z,1.12,6),cyl((6,6,-1),Z,1.68,6))
 part(coupon,'04 Insert coupon M3 left M2 right')
