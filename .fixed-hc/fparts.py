from screen import *
c,h=pickle.load(open('check.p','rb'))
for tag in ['c96','c97','c14','c15','c82',100,90,'Neb']:
 m=c.get(tag,h.get(tag));z=m.vertices[:,2];r=np.hypot(*m.vertices[:,:2].T)-.75
 print(tag,*(round(float(np.degrees(np.arctan2(z+delta,r)).min()),2)for delta in [0.64,2,3,5,6.25,7,7.5,8,9]))
for name in ['c96','c97']:
 m=c[name]
 for z in [8.1,10.1,12,13.2,15,16,17,18]:
  s=tm.intersections.mesh_plane(m,[0,0,1],[0,0,z]).reshape(-1,3)
  if len(s):print(name,z,*np.round(np.r_[s.min(0)[:2],s.max(0)[:2]],2))
