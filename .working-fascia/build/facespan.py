import trimesh as tr,numpy as np, shapely as sh,sys
def rim(n):
 m=tr.load(n+'.stl')
 t=m.triangles
 a=np.max(abs(t[:,:,1]-10),axis=1)<.0004
 return sh.union_all(sh.polygons(t[a][:,:,[0,2]]))
if __name__=='__main__':
 for f in sys.argv[1:]:
  p=rim(f);print(f,p.geom_type,p.area,p.bounds)
  for q in sh.get_parts(p):
   print(round(q.area,2))
   for ring in [q.exterior,*q.interiors]:
    print(' '.join(f'{x:.2f},{z:.2f}' for x,z in ring.simplify(.07).coords))
