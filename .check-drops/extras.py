from recheck import *
from calcs import *
from scipy.spatial import cKDTree
if __name__=='__main__':
 for k in ['HX458','HX485','HX484','HX469']:
  m=tie(k if k!='HX469' else 'HX458')
  if k=='HX469':m.apply_translation([-88,0,0])
  t=tr.collision.CollisionManager();t.add_object(k,m)
  for l in ['HX470','HX441','HX442','HX484']:
   if l!=k and t.min_distance_single(tie(l))<1:print('tight',l,k)
  orig=json.load(open('two.json'))
  for j in ids:
   a=R[j] if j not in orig else [q+[4] for q in orig[j]]
   p=rounded(a,.22)
   r=float(net[j]['Diameter'])*.5
   mid=m.bounds.mean(0); dd=np.linalg.norm(p-mid,axis=1)
   if dd.min()>10:continue
   q=p[dd<10];v=tr.proximity.closest_point_naive(m,q)[1].min()-r
   print(k,j,q[np.argmin(abs(q[:,1]-mid[1]))].round(1),round(v,2))
