from geo import *
from opt import *
from pathlib import Path
import csv
pose=pieces()
rot,off,h=placed(21,270)
q=rot@ball+off
l=-205.449-q[2]-4.35
newT=off+[0,0,l];Zs=H[1+20*360+270]+l
print('center XYZ before lift',q,'top lift',l-.65,'ring lift',l,'carriage',Zs)
kit=list(assembly())
new=tm.util.concatenate([mesh(g) for n,g,c in kit]+[mesh(g)for g in unused()])
plates=tm.util.concatenate([mesh(g)for n,g,c in plate()[:10]])
d=pickle.load(open('../../../.working-wire-motion/newhead.pkl','rb'))
refs=[tm.Trimesh(*v,process=False)for k,v in d.items() if k!='31_57' and not k.startswith('rail')]
nozzle=wrap(tm.util.concatenate(refs))
added=wrap(new)
bed=wrap(plates)
trsf(added,rot,newT);trsf(bed,rot,newT)
for tag in ['duct','static','frame','back','gantry','clip']:
 ob=wrap(tm.util.concatenate(pose[tag]));print(tag,round(dist(added,ob)[0],2),round(dist(bed,ob)[0],2),flush=True)
beam=wrap(tm.util.concatenate(pose['beam']))
for dy in [-8,0,8]:
 trsf(beam,np.eye(3),[0,q[1]-153.251+dy,0]);print('beam',dy,dist(added,beam),dist(bed,beam),flush=True)
# Axis-aligned broad-phase check across full nominal XY rectangle for level bed at contact.
Y0=153.251+125
for z in [0.,1.,2.,3.,4.,6.,8.]:
 vv=np.vstack([g.vertices for g in refs]);a=vv[vv[:,2]<z-.6398]
 if not len(a):continue
 print('nozzle plus height',z,'largest Y',round(float(Y0+a[:,1].max()),2))
# Check installed Bambu upper hot end including the sock, each approach, tip and switches.
tgt=wrap(mesh(kit[16][1]))
obb=wrap(tm.util.concatenate([mesh(g)for n,g,c in kit if 'Stylus' not in n]+[mesh(g) for g in unused()]))
trsf(tgt,rot,newT);trsf(obb,rot,newT)
for di,dj in [(1,0),(-1,0),(0,1),(0,-1)]:
 minimum=[100.,100.]
 for ds in list(np.arange(8.,3.01,-.1))+[3]:
  trsf(nozzle,np.eye(3),np.array([q[0]+di*ds,q[1]+dj*ds,-204.809]))
  minimum=np.minimum(minimum,[dist(nozzle,bed)[0],dist(nozzle,obb)[0]])
  dl=dist(nozzle,tgt)[0]
  if dl<.012:break
 print('arm',di,dj,'first touch',round(ds,2),'minimum to sheet and mount',minimum,'ball gap',dl,flush=True)
trsf(nozzle,np.eye(3),np.array([q[0],q[1],-204.809]))
for dh in [-4.,-.71,-.65]:
 for a in [tgt,bed,obb]:trsf(a,rot,newT+[0,0,dh])
 print('top',dh,'sheet',dist(nozzle,bed)[0],'holder',dist(nozzle,obb)[0],'stylus',dist(nozzle,tgt)[0],flush=True)
