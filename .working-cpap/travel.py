from examine import *
from frame import fixed
import csv
new=getParts('35','36','37')
d=fixed()
# Narrow the static sweep to relevant structures for the added parts.
frame=tm.collision.CollisionManager()
for k,m in d.items():
 if k.startswith('10/') and 196<=int(k[3:])<272:continue
 if m.bounds[1,2]<-190 or m.bounds[0,2]>-20:continue
 frame.add_object(k,m)
movers={}
for k,(s,c,l) in new.items():
 if 'spacer' in k or 'screw' in k or 'socket ' in k and 'XT' not in k:continue
 t=mesh(s)
 movers[k]=t.copy().apply_translation(origin)
allparts=tm.util.concatenate(list(movers.values()))
print('bounds ',allparts.bounds,flush=True)
rows=[]
for y in np.linspace(-125,125,11):
 for x in np.linspace(-125,125,11):
  M=tm.transformations.translation_matrix([x,y,0])
  cross,who=frame.in_collision_single(allparts,transform=M,return_names=True)
  rows.append((x,y,round(np.linalg.norm(origin+np.array([x-46,y+26,166])-[-142,363.4,-160]),1),' '.join(sorted(who))))
with open('poses.csv','w') as f:
 w=csv.writer(f); w.writerow(('X from saved position (mm)','Y from saved position (mm)','Cuff to rear clip chord (mm)','Intersecting static references'))
 w.writerows(rows)
print(len(rows),len([r for r in rows if r[-1]]),max(r[2] for r in rows),[r for r in rows if r[-1]][:12])
