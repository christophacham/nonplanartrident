from design import *
for k in 'DCR':
 for obs in ['stock10','stock32','../flush','duct33','duct34','../s-1','../s1']:
  c=tm.collision.CollisionManager();c.add_object(obs,view(obs)); print(k,obs,min((round(c.min_distance_single(view(i)),4),i) for i in hot[k]),flush=True)
for i in ['dd29shift','mR','stock42','stock10','stock19','stock17','stock1','../flush','duct33','duct34','stock45','stock43','stock55','stock32','stock33','stock34','stock40','stock8']:print(i,round(rd(i).Volume()/1000,3))
print('other mass',sum(view(i).volume for i in fixed if i not in ['stock10','stock19','stock17','stock1','../flush','duct33','duct34','stock45','stock43','stock55','stock32','stock33','stock34','stock40','stock8'])*.00785)
