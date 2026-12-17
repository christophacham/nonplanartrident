from readbay import *
import trimesh as tr,sys,math
def getside(i):
 return get(51).Solids()[i]
def calc(i):
 o=getside(i)
 x=max(o.Faces(),key=lambda f:f.Area()).Center().x
 parity=1 if i==2 else -1
 faces=sorted([f for f in o.Faces() if f.geomType()=='PLANE' and abs(f.Area()-65.97345)<.001],key=lambda f:f.Center().y)
 y=faces[0].Center().y
 z=max(f.Center().z for f in faces)
 shift=x-faces[0].Center().x
 return o,x,parity,y,z,shift
def cleanmesh(t):
 t.merge_vertices(digits_vertex=5)
 t.update_faces(t.unique_faces() & t.nondegenerate_faces())
 t.remove_unreferenced_vertices()
 if not t.is_volume:t.fill_holes()
 return t
def export(k,n):
 k.exportBrep(n+'.brep')
 k.exportStl(n+'.stl',tolerance=.012,angularTolerance=.09,relative=False)
 t=cleanmesh(tr.load(n+'.stl'))
 t.export(n+'.stl')
 print(n,'Volume',round(k.Volume(),3),t.is_volume,round(t.volume,3),len(k.Solids()),k.isValid(),bb(k),flush=True)
def flatten(i,notch=1,inner=15.3,outer=28.6):
 o,x,s,y,z,shift=calc(i)
 print('parameters',i,x,y,z,shift,flush=True)
 def cyl(d,b,h,r,t):return c.Solid.makeCylinder(r,t,(x-s*d,b,h),(-s,0,0))
 # Flatten projecting pads and recess the screw head shoulders with them.
 plane=c.Solid.makeBox(3,170,82,(x if s>0 else x-3,111,-591))
 t=o.cut(plane).clean()
 pads=[];holes=[]
 for a in (y,y+50,y+75,y+125):
  for h in (z,z-50):
   pads.append(cyl(.3,a,h,3.55,1.5))
   holes.append(cyl(-.25,a,h,2,2.2))
 t=t.fuse(*pads).clean().cut(*holes).clean()
 if notch and i==3:
  cutters=[]
  for a in (y+25,y+100):
   profile=cyl(-.5,a,z-25,outer,notch+.5)
   if inner>0:profile=profile.cut(cyl(-1,a,z-25,inner,notch+2))
   cutters.append(profile)
  t=t.cut(*cutters).clean()
 return t
def orient(t,i):
 r=t.copy()
 r.apply_transform(tr.transformations.euler_matrix(0,math.pi/2*(1 if i==2 else -1),np.deg2rad(-47.5)))
 r.apply_translation([-r.bounds[:,0].mean(),-r.bounds[:,1].mean(),-r.bounds[0,2]])
 return r
if __name__=='__main__':
 i=int(sys.argv[1]);n=sys.argv[2];v=flatten(i,*[float(x) for x in sys.argv[3:]])
 export(v,n)
 print('high area',[(bb(k),round(k.Area(),2)) for k in v.Faces() if k.Area()>2000][:4])
