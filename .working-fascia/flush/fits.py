import trimesh as t,sys
for name in ['grille','liner','newbody','newback','foot9','foot14']:
 m=t.collision.CollisionManager()
 s=t.load(name+'.stl')
 m.add_object('a',s)
 print(name,len(s.faces),s.is_volume)
 for p in ['plug1','plug4','plug7','plug10','../w0','../w1','../w2','../w3','glass','foot9','foot14','base16','base10','base15','end3','end2','../w2']:
  if name==p:continue
  obj=t.load(p+'.stl' if p.startswith(('foot','end','../')) else '../ideas/'+p+'.stl')
  if obj.bounds[0,0]>s.bounds[1,0]+4 or obj.bounds[1,0]<s.bounds[0,0]-4: continue
  yes,d=m.in_collision_single(obj,return_data=True)
  if yes:print('hit',p,len(d),d[0].point.round(2))
  else:
   dist,data=m.min_distance_single(obj,return_data=True)
   if dist<8:print(p,round(dist,3),data.point('a').round(2))
