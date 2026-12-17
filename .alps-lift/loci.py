from check import *
d=get('groups')
li=list(d.values())
for a,b in [(0,5),(1,5),(2,4),(3,5),(4,5),(5,2)]:
 c=cm(li[a])
 for n,k,t in li[b]:
  h,s,q=c.in_collision_single(t,return_names=True,return_data=True)
  if not h:continue
  for w in s:
   pts=np.array([v.point for v in q if w in v.names])
   print(n,w,pts.min(0).round(2),pts.max(0).round(2))
