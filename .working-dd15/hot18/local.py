import trimesh as tm,numpy as np
for j in range(60):
 m=tm.load('../g%d.stl'%j)
 print(j,' '.join('%.2f'%t for t in m.bounds.ravel()),round(m.volume,1))
for n in ['Dmount','Cmount','Rmount','high','../Nebula','../clean17']:
 m=tm.load(n+'.stl');print(n,m.bounds.round(2).ravel(),m.volume)
