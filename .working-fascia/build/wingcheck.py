import trimesh as tr,numpy as np,sys
m=tr.load(sys.argv[1]+'.stl')
# use x/z on buildplate. sample projected down-facing area by x/z range
xs=np.arange(0,181,10);zs=np.arange(0,71,5)
for s in [1,-1][:1]:
 for t in [.707,.89]:
  a=(m.face_normals[:,1]>t)&(m.triangles_center[:,1]<9.99)
  print('s',s,'threshold',t)
  print('   '+' '.join(f'{x:3d}' for x in xs[:-1]))
  for z,v in zip(zs,np.histogram2d(-520-m.triangles_center[a,2],s*m.triangles_center[a,0],(zs,xs),weights=m.area_faces[a]*m.face_normals[a,1])[0]):
   print(f'{z:2d} '+' '.join(f'{x:3.0f}' if x>.05 else '  .' for x in v))
