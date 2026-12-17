from examine import *
from frame import fixed
import csv
new=getParts('35','36','37')
d=fixed()
frame=tm.collision.CollisionManager(); gantry=tm.collision.CollisionManager()
for k,m in d.items():
 if m.bounds[1,2]<-192 or m.bounds[0,2]>-20:continue
 j=int(k[3:]) if k.startswith('10/') else -1
 if 261<=j<=268 or j in [361,362]:continue
 if 157<=j<=271 or 287<=j<=292 or 334<=j<=346:gantry.add_object(k,m)
 else:frame.add_object(k,m)
movers={}
for k,(s,c,l) in new.items():
 t=mesh(s);movers[k]=t.copy().apply_translation(origin)
allparts=tm.util.concatenate(list(movers.values()))
print('bounds ',allparts.bounds,flush=True)
rows=[]
for y in [-125,125,-100,100,-75,75,-50,50,-25,25,0]:
 for x in [-125,125,-100,100,-75,75,-50,50,-25,25,0]:
  M=tm.transformations.translation_matrix([x,y,0])
  cross,who=frame.in_collision_single(allparts,transform=M,return_names=True)
  g,ids=gantry.in_collision_single(allparts,transform=tm.transformations.translation_matrix([x,0,0]),return_names=True)
  if g or cross:print(x,y,who,ids,flush=True)
  rows.append((x,y,round(np.linalg.norm(origin+np.array([x-46,y+26,166])-[-142,363.4,-160]),1),' '.join(sorted(who|ids))))
with open(out/'Rigid clearance screen.csv','w') as f:
 w=csv.writer(f); w.writerow(('X from saved position (mm)','Y from saved position (mm)','Cuff to rear clip chord (mm)','Intersecting references'))
 w.writerows(rows)
print(len(rows),len([r for r in rows if r[-1]]),max(r[2] for r in rows))
