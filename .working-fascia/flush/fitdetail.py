import trimesh as tr
parts=['sweep','closed','newbody','newred']
for name in parts:
 s=tr.load(name+'.stl')
 m=tr.collision.CollisionManager()
 m.add_object('layer',s)
 print(name,s.is_volume)
 for p in ['plug1','plug4','plug7','plug10','../w0','../w1','../w2','../w3','glass','foot9','foot14','base16','base10','base15']:
  f=tr.load(p+'.stl' if p.startswith(('../','foot')) else '../ideas/'+p+'.stl')
  if (s.bounds[1]<f.bounds[0]-3).any() or (s.bounds[0]>f.bounds[1]+3).any():continue
  dist,inf=m.min_distance_single(f,return_data=True)
  if dist<0.001 or p.startswith('../') or p.startswith('plug') or p.startswith('foot'):print(name,p,round(dist,3),inf.point('layer').round(2))
