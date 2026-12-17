import trimesh as t
import sys
for opt in sys.argv[1:]:
 m=t.collision.CollisionManager()
 for piece in ['body','shadow','red']:
  s=t.load(opt+piece+'.stl')
  m.add_object(piece,s)
 for p in ['plug1','plug4','plug7','plug10','../w0','../w1','../w2','../w3','glass','base10','base9','base16']:
  obj=t.load(p+'.stl')
  dist, nam, data=m.min_distance_single(obj,return_name=True,return_data=True)
  print(opt,p,round(dist,3),nam,data.point(nam).round(2))
