import os,sys,json,itertools
sys.path[:0]=[os.environ['OUT']+'/Source',os.environ['D']]
from check import get,query
from cover import *
import trimesh as tm,fcl
def mesh(g):
 v,t=g.tessellate(.012,.08)
 return tm.Trimesh([p.toTuple() for p in v],t,process=False)
def merge(gs):return tm.util.concatenate([mesh(g) for g in gs])
def group(m):
 o=fcl.BVHModel();o.beginModel(len(m.faces),len(m.vertices));o.addSubModel(np.float64(m.vertices),np.int32(m.faces));o.endModel()
 return fcl.CollisionObject(o)
def gap(a,b):
 return fcl.distance(a,b,fcl.DistanceRequest(),fcl.DistanceResult())
def shift(g,d):
 g.setTransform(fcl.Transform(np.eye(3),np.array([0.,0.,float(d)])))
def overlap(a,b):return sum(s.Volume() for s in a.intersect(b).Solids())
def hardware():
 front=[];mount=[];moving=[]
 for lx,z in lidholes+fixed:
  y=yf if (lx,z) in lidholes else ys
  front+=[yhole(lx,z,1.5,y,8),yhole(lx,z,2.85,y-1.68,1.68)]
 for top in [False,True]:
  for x in up if top else down:
   y=386 if top else 390
   h=-175.2 if top else -494.8
   direction=1 if top else -1
   mount.extend([pin((x,y,h),(0,0,direction),2.5,10),pin((x,y,h),(0,0,-direction),4.8,2.8)])
 for z in [-341.,-357.]:
  moving.extend([pin((-237.0003,382.5,z),X,1.5,25),pin((-238.6603,382.5,z),X,2.8,1.66),pin((-232.0003,382.5,z),X,2.75,10).cut(pin((-233,382.5,z),X,1.6,12))])
 return front,mount,moving
def loadparts():
 v=kit();return [p[1] for p in v]
if __name__=='__main__':
 gs=loadparts()
 a=cq.importers.importStep(str(D/'Inside cover - level.step')).val()
 assert len(a.Solids())==5 and a.isValid()
 for (name,g),s in zip(kit(),sorted((D/'CAD').glob('*.step'))):
  h=cq.importers.importStep(str(s)).val()
  print(s.name,h.isValid(),len(h.Solids()),'delta volume',round(h.Volume()-g.Volume(),5))
  assert h.isValid() and len(h.Solids())==1
 front,mount,moving=hardware()
 for i,j in itertools.combinations(range(5),2):
  q=overlap(gs[i],gs[j]);print('parts',i+1,j+1,q)
 for i,g in enumerate(gs):
  for j,s in enumerate(front+mount+moving):
   q=overlap(g,s)
   if q>1e-5:print('Hardware interference',i,j,round(q,5))
 fixedbody=group(merge(gs[:4]+front+mount))
 saddlebody=group(merge([gs[4]]+moving))
 part=group(merge([gs[4]]))
 run=[]
 for dz in np.arange(-110,90.01,.25):
  shift(saddlebody,dz);run.append([dz,gap(saddlebody,fixedbody)])
 np.savetxt('sweep.csv',np.array(run),delimiter=',',fmt='%.4f',header='Rear delta mm,Saddle and bolts to housing and bolts mm',comments='')
 print('saddle v channel min',min(run,key=lambda r:r[1]))
 shift(saddlebody,0)
 chassis=[];rails=[];rear=[];bed=[]
 for n,c,v,t in get():
  if n=='plate':bed.append(tm.Trimesh(v,t,process=False));continue
  if n=='rear':rear.append(tm.Trimesh(v,t,process=False));continue
  if n in ('fl','fr'):continue
  s=v[t];k=(s.max(1)>[-357,305,-528]).all(1)&(s.min(1)<[-168,410,-128]).all(1)
  if not k.any():continue
  m=tm.Trimesh(v,t[k],process=False);m.remove_unreferenced_vertices()
  if c=='4b4b4b' and n in ('frame','gantry'): rails.append(m)
  else:chassis.append(m)
 for nn,sel in [('chassis excl extrusions',chassis),('frame and gantry extrusions',rails),('rear carriage',rear)]:
  g=group(tm.util.concatenate(sel))
  print(nn,'at level gap to saddle plastic',gap(g,part))
  if nn.startswith('rear'):
   print('rear to fixed',gap(g,fixedbody))
   print('minimum rear to fixed',min((gap(g,fixedbody),dz) for dz in np.arange(-110,90.1,1.) if shift(g,dz)==None))
  else:
   print('saddle with hardware to',nn,min((gap(g,saddlebody),dz) for dz in np.arange(-110,90.1,1.) if shift(saddlebody,dz)==None))
   print('fixed and bolts to',nn,gap(g,fixedbody))
   for i,ref in enumerate([*gs[:4]]+mount):
    print(' part',i,'distance',round(gap(group(mesh(ref)),g),4))
 lift=cq.importers.importStep(str(D.parent/'20 R2 magnetic lift.step')).val().Solids()
 for i in [78,99,100,101,102,103,104,105,106,107,108]:
  h=lift[i]
  for j,s in enumerate([gs[-1]]+moving):
   if j in [1,4] and i!=78:continue
   q=overlap(s,h)
   if q>1e-5:print('Arm overlap',i,j,q)
 print('rear nut support to saddle',gs[-1].distance(lift[78]))
 print('rear max y of plate for study, conservative, local dim calculation')
 sys.path.append(str(D.parent/'Source'))
 from r2 import config
 p=tm.util.concatenate(bed)
 arr=np.array(list(itertools.product(*np.stack(p.bounds).T)))
 arr[:,2]+=340
 vals=[]
 for a in range(31):
  for d in range(360 if a else 1):
   r,o,dz=config(a,d)
   vals.append(((arr@r.T+o)[:,1].max(),a,d))
 print(max(vals))
