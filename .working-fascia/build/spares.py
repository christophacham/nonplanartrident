from flushside import *
def gasket(k):
 y=157.874978162+75*k;z=-551.9218
 # Rounded 60 mm frame, bore Ø57.6, screw holes Ø4.4
 q=c.Workplane('YZ',origin=(-11.00059961,y,z)).rect(60,60).extrude(1).edges('|X').fillet(5).val()
 return q.cut(c.Solid.makeCylinder(28.8,3,(-12,y,z),(1,0,0)),*[c.Solid.makeCylinder(2.2,3,(-12,y+i,z+j),(1,0,0)) for i in (-25,25) for j in (-25,25)])
if __name__=='__main__':
 for i in (0,1):export(gasket(i),'spacer'+str(i))
 m=tr.load('spacer0.stl')
 m.apply_transform(tr.transformations.rotation_matrix(np.pi/2,[0,1,0]));m.apply_translation([-m.bounds[:,0].mean(),-m.bounds[:,1].mean(),-m.bounds[0,2]])
 assert m.is_volume
 m.export('flankpack/Right fan spacer - print two.stl')
