from r2 import *
import trimesh as tm, fcl,sys
def mesh(g):
 v,f=g.tessellate(.025,.14)
 return tm.Trimesh([p.toTuple() for p in v],f,process=False)
def wrap(gs):
 m=tm.util.concatenate([mesh(g) for g in gs]);o=fcl.BVHModel();o.beginModel(len(m.faces),len(m.vertices));o.addSubModel(np.array(m.vertices,dtype=float),np.array(m.faces,dtype=np.int32));o.endModel()
 return fcl.CollisionObject(o)
def stepat(o,z,R=np.eye(3),xy=(0.,0.)):
 o.setTransform(fcl.Transform(np.ascontiguousarray(R),np.array([*xy,z],dtype=float)))
def gap(o,p):return fcl.distance(o,p,fcl.DistanceRequest(),fcl.DistanceResult())
def hit(o,p):return fcl.collide(o,p,fcl.CollisionRequest(num_max_contacts=1),fcl.CollisionResult())>0
def sub(L):return wrap([g for n,g,c in L])
if __name__=='__main__':
 L=parts();I=np.eye(3);z0=CENTER[2];air=[s for fn in ('Nonplanar ducts/12032 pair - installed.step','41 Eco blower and PTFE.step','Four-wall truss arms/42 CPAP - hose and umbilical.step') for s in cq.importers.importStep(str(HERE.parent/fn)).val().Solids()]
 post=cq.Shape.importBrep(str(HERE/'references/guides.brep')).Solids()
 fixed=[post[i] for i in [47,56,65,114,115,116,117,118]]+[cq.Shape.importBrep(str(HERE/'references/panels.brep')).Solids()[i] for i in (11,41)]+[tube(x,y,-500,-220,4.05) for x,y in NUT]
 F=wrap(fixed);D=wrap(air);B=sub(L[0]);P=sub(L[0][:10]);S=sub(L[0][11::2]);Q=sub(L[0][10::2])
 G=[sub(l) for l in L[1:]];A=[sub(l[:1]+l[3:21]) for l in L[1:]]
 Z=[sub(l[:21]) for l in L[1:]]
 errors={};mins={};count=0;sw=[]
 def check(n,u,v,dist=False):
  if hit(u,v):errors[n]=errors.get(n,0)+1
  elif dist:mins[n]=min(mins.get(n,1e4),gap(u,v))
 for k in range(3):
  stepat(Z[k],z0)
  check('rail'+str(k),Z[k],F,True)
  for z in range(-415,-265,3):
   stepat(G[k],z)
   check('cooling'+str(k),G[k],D,True)
 print('linear',errors,mins,flush=True)
 for tilt in range(31):
  for d in range(0,360 if tilt else 1,5):
   r,o,dz=config(tilt,d)
   for j in [B,S,P,Q]:stepat(j,z0+o[2],r,o[:2])
   sample=tilt in (0,15,30) and d%30==0
   check('plate and fixed',B,F,sample);check('plate and airflow',B,D,sample)
   for k in range(3):
    for g in (A,G):stepat(g[k],z0+dz[k])
    check('holder and plate',G[k],P,sample);check('holder and post',G[k],S,sample);check('ball except rods',A[k],Q,sample)
   count+=1
   sw.append((tilt,d,*list(dz),*list(np.sum((pose(tilt,d)[2]-bflat)[:,:2]*DIR,axis=1))))
  if tilt%5==0:print(tilt,count,errors,mins,flush=True)
 np.savetxt(HERE/'Midstroke check.csv',sw,delimiter=',',fmt='%.5f',header='Tilt deg,Heading deg,FL Z,FR Z,Rear Z,FL slide,FR slide,Rear slide')
