from tube import *
import shapely as s
for k,(r,pp) in examples.items():
 if k=='E':
  for dest in [[-69,352,-511],[-69,349,-511],[-56,366,-513],[-55,366,-511],[-88,366,-512],[-69,345,-522]]:
   qu=pp[:-1]+[[*dest,0]]
   qu[-2][2]=dest[-1]
   print('eco',dest,tubecheck(qu,2.5,ignore=['01 Controller','41 12'],reach=3))
 elif k=='R':
  for x,y in [(-28.5,105),(-27,105),(-27.4,104.7),(-28.5,104.5)]:
   a=tr.Trimesh(*nodes['01 Controller and BLDC'])
   for z in [-503.1,-507.9,-510,-515.8]:
    p=tr.intersections.mesh_plane(a,[0,0,1],[0,0,z])
    print(x,y,z,round(s.distance(s.multilinestrings(s.linestrings(p[:,:,:2])),s.Point(x,y)),2))
for k in ['L','R','U','E']:
 r,pp=examples[k]
 print(k,'existing tight points',tubecheck(pp,r,ignore=['01 Controller','02 Power','41 12','cpap1','fan1','fan7'],reach=3.5))
