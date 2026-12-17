from check import *
import numpy as np,pickle,csv
def envelope():
 scene=pickle.load(open(root/'.working-dock/scene.pkl','rb'))
 q=Group([(tag+str(j),c,m.copy().apply_translation([195,0,-Z])) for j,((tag,c),m) in enumerate(scene.items()) if tag in ['Frame','Idler','Post']])
 row=[]
 for v in ['Tray','Lift']:
  loc=[0,-32,0] if v=='Tray' else [0,64,198]
  a=frame(v);a.attach(moving(v),loc)
  for k,x in zip(codes[1:],tips[1:]):
   raw=Group()
   for n,c,m in get(k):
    if n.startswith('Core'):continue
    raw.append((n,c,m))
   a.attach(raw,[x,*loc[1:]])
   a.cube('Core box',black,(x,loc[1],loc[2]+34),(25,31,68))
  parts=cm(q+a)
  head=get('head')+get('B').filtered(lambda n:not n.startswith('Core'))
  m=combine(head);m2=tm.creation.box(extents=[24,26,49.2]).apply_translation([0,2.5,24.6])
  for x in np.linspace(-125,125,11):
   for y in np.linspace(30.8,280.8,11):
    p=T([x,y,0])
    ok=parts.in_collision_single(m,p) or parts.in_collision_single(m2,p)
    row.append([v,round(x-195,2),round(y,2),'intersection' if ok else 'clear'])
    if ok:print('HIT',x,y,v,parts.in_collision_single(m,p,return_names=True))
 with open(out/'Parked bar XY screen.csv','w')as f:
  wr=csv.writer(f);wr.writerow(['Rack','Tip X CAD mm','Tip Y CAD mm','Rigid mesh sample']);wr.writerows(row)
 print(len(row),'samples',len([r for r in row if r[-1]=='intersection']),'hits',flush=True)
if __name__=='__main__':envelope()
