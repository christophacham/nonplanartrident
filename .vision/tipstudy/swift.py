from check74 import *
from show74 import *
from pathlib import Path
geo=geocache()
a=cq.importers.importStep(str(out/'74 Nozzle camera.step')).solids().vals()
d={}
for i,((k,m),b) in enumerate(zip(assembly.items(),a)):
 q=b.translate(tuple(-n.datum))
 bds=n.bb(q)
 assert k not in d
 d[k]=q
 if i<6 or k.startswith('Lead')or k.startswith('Lacing') or k.startswith('Flex'):
  for name,g in geo.items():
   if (np.minimum(bds[1],n.bb(g)[1])-np.maximum(bds[0],n.bb(g)[0])).min()<.00001:continue
   if name=='32_0' and k.startswith(('Flex','Lacing')):continue
   vol=q.intersect(g).Volume()
   assert vol<1e-5,(k,name,vol)
print('Body fits validated')
combo=tm.util.concatenate(list(assembly.values()))
print('Min cone margin',margin(combo))
for k,m in [('CPAP',air),('Dual',fan)]:
 fit=cmap({a:b for a,b in (m|fixed).items() if a!='32_0'})
 print(k,fit.min_distance_single(combo,return_name=True),cmap(m).min_distance_single(combo,return_name=True))
for x in [-16.135,16.135]:
 driver=tm.creation.cylinder(radius=1.45,segment=[[x,-47,19.445],[x,-23.69,19.445]])
 print(x,'key access',tm.collision.CollisionManager if False else cmap(assembly).min_distance_single(driver,return_name=True))
# optical test with full body and both duct sets
for k,m in [('CPAP',air),('Dual',fan)]:
 obs=fixed|m|{a:b for a,b in assembly.items()if a!='EZON Optical glass'}
 sc=scene(obs)
 pts=O+np.array([[0,-.75,-.20],[1,0,-.20],[-1,0,-.20],[0,1,-.20],[0,0,0]])
 t,b=shoot(sc,np.tile(P,(5,1)),pts-P)
 print(k,t,b)
