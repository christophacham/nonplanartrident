from screen import *
# Additional bounded scans for contact with the surrounding machine
bb=allshoe.bounds
print('shoe',bb)
m=cm({'dock':stop})
def region(name,a,b,g):
 low=datum+np.r_[a,0]+g.bounds[0]
 high=datum+np.r_[b,0]+g.bounds[1]
 env=tm.creation.box(extents=high-low).apply_translation((high+low)/2)
 print(name,'vs dock',m.min_distance_single(env))
 A,G=frame()
 print(name,'vs frame',cm(A).min_distance_single(env,return_name=True))
region('right strip',(10,0),(250,250),allshoe)
region('left strip',(0,31),(10,250),allshoe)
region('dock entry',(2,2.2),(22,2.2),allshoe)
for angle_test in [0,5,10,15,17,19,20]:
 v=move(lever,angle_test)
 g=read('31_44')
 dy=10*sin(radians(angle_test))+1.744*(1-cos(radians(angle_test)))
 print('angle',angle_test,'slide model',round(dy,2),'lever vs housing',round(v.intersect(g).Volume(),5))
 for n in [46,52,47]:
  q=read('31_'+str(n)).translate((-.00055*dy,dy,0))
  print(n,[round(q.intersect(x).Volume(),5) for x in [g,v]])
