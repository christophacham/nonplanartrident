import trimesh as tr,numpy as np,shapely as sh,sys
m=tr.load(sys.argv[1]+'.stl')
for x in [-155,-124,-100,-86,-77,-74,-70,-51.85,-48.8,-33,0,77,95,111,139,151,162]:
 q=m.section(plane_origin=[x,0,0],plane_normal=[1,0,0])
 print('x',x)
 for p in q.discrete:
  print(' '.join(f'{y:.1f},{z+520:.1f}' for y,z in sh.LineString(p[:,1:]).simplify(.1).coords))
