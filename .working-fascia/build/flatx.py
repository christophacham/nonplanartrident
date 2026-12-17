import trimesh as tr, numpy as np,shapely as sh
for i,n in enumerate(['sideLive2','trymesh2','sideLive3','trymesh3','endsRev','pmesh4']):
 m=tr.load(n+'.stl');j=int(i>3)
 x=m.bounds[int(i<2),j]
 a=m.triangles[np.max(abs(m.triangles[:,:,j]-x),axis=1)<.0002];g=sh.union_all(sh.polygons(a[:,:,[1-j,2]]))
 print(n,m.bounds.flatten().round(3),m.is_volume,round(g.area,1),len(sh.get_parts(g)),len(g.interiors) if g.geom_type=='Polygon' else '')
