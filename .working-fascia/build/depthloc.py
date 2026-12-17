import numpy as np,trimesh as tr
m=tr.load('sideLive2.stl')
for y in [120,195]:
 coords=[(y+yy,-520-h) for h in range(1,62) for yy in [0,1,2.5,3.5,4.5]]
 a,k,j=m.ray.intersects_location(np.array([[-379,b,c] for b,c in coords]),np.tile([-1,0,0],(len(coords),1)),multiple_hits=True)
 for h in list(range(1,14))+list(range(44,62)):
  print(y,h,' '.join(','.join(f'{d:.1f}' for d in sorted(-a[k==i,0]-380)) or '-' for i in range((h-1)*5,h*5)))
