from basic import *
import shapely as sh
for k in ['01 Controller and BLDC','02 Power','2772','2792','2775','2813']:
 a=obj(k)
 for z in {'2772':[-527],'2792':[-518],'2775':[-530],'2813':[-535],'01 Controller and BLDC':[-511,-516.6,-520,-525],'02 Power':[-514,-520,-530]}[k]:
  s=a.section([0,0,1],[0,0,z]);print(k,z)
  if not s:continue
  c=[]
  for p in s.discrete:
   b=p[:,:2]
   if b.max(0)[0]>-66 and k.startswith('01'):continue
   if k in ['2813','2775']and np.ptp(b,axis=0).max()<7:continue
   if sh.Polygon(b).area<.2:continue
   c.append([*b.mean(0).round(1).tolist(),*np.ptp(b,0).round(2).tolist()])
  print(c[:18],len(c))
