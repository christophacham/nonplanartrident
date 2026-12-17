from geom import *
exec(open('now.py').read().split("if __name__")[0].replace('R2 Main drop audit.glb','00 Trident R2 250 - Nonplanar.glb'))
for pair in [[-362.51,376],[-27.49,376],[-369.5,374],[-14.1,376.1]]:
 x,y=pair
 o=tr.creation.cylinder(2.5,276,sections=32).apply_translation([x,y,-360]);l,h=o.bounds
 cm=tr.collision.CollisionManager();cm.add_object('col',o)
 print(pair)
 for i,(ll,hh) in B.items():
  if np.any(ll>h+.75) or np.any(hh<l-.75):continue
  d=cm.min_distance_single(mesh(i))
  if d<.75:print(i,N[i][:34],ll.round(1),hh.round(1),d)
