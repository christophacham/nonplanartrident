from render import *
hh=get('hot')['B']
print([(n,c,m.bounds.round(3))for n,c,m in hh])
pic('bdiag',{'hot':group(hh)},[-.6,1,.45],[0,2,25],59,520,645,2)
pic('bdiag2',{'hot':group(hh)},[.32,-1,.16],[0,2,25],59,520,645,2)
b=hh[0][2]
for z in [5,9,12,20,23,26,30,32,34,39.8,42,46.2]:
 q=tm.intersections.mesh_plane(b,[0,0,1],[0,0,z]).reshape(-1,3)
 if q.size:print(z,q.min(0).round(2),q.max(0).round(2))
