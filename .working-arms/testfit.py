from beam import *
from study import *
def inputs(name):
 L=[list(plate())]
 for k in range(3):
  G=cq.Shape.importBrep(name+str(k)+'.brep')
  assert len(G.Solids())==1 and G.isValid()
  L.append(slimset(k,G))
 return L
def stat(L):
 for i,ls in enumerate(L[1:]):
  for j,(n,g,c) in enumerate(ls[:21]):
   for k,(m,h,d) in enumerate(ls[j+1:],j+1):
    if j and j>8:continue
    v=contact(g,h)
    if v>.0005:print('CLASH',i,j,k,n,m,round(v,5),flush=True)
  for j,k in [(0,1),(0,2),(0,3),(0,4),(1,4),(3,4),(0,30),(0,21)]:print(i,j,k,ls[j][1].distance(ls[k][1]),flush=True)
def sweep(L):
 air=[s for fn in ('Nonplanar ducts/12032 pair - installed.step','41 Eco blower and PTFE.step') for s in cq.importers.importStep(str(HERE.parent/fn)).val().Solids()]
 post=cq.Shape.importBrep(str(HERE/'references/guides.brep')).Solids()
 fixed=[post[i] for i in [47,56,65,114,115,116,117,118]]+[cq.Shape.importBrep(str(HERE/'references/panels.brep')).Solids()[i] for i in (11,41)]+[tube(x,y,-500,-220,4.05) for x,y in NUT]
 F=wrap(fixed);D=wrap(air);P=sub(L[0][:10]);S=sub(L[0][11::2]);Q=sub(L[0][10::2])
 G=[sub(l) for l in L[1:]];A=[sub(l[:1]+l[3:21]) for l in L[1:]]
 Z=[sub(l[:21]) for l in L[1:]]
 errors={};mins={};count=0;sw=[]
 def check(n,u,v,where,dist=True):
  if hit(u,v):errors[n]=errors.get(n,0)+1
  elif dist:mins[n]=min(mins.get(n,(1e4,)),(gap(u,v),where))
 for k in range(3):
  stepat(Z[k],-340)
  check('rail'+str(k),Z[k],F,'mid')
  for z in range(-415,-265,3):
   stepat(G[k],z)
   check('cooling'+str(k),G[k],D,z)
 print('linear',errors,mins,flush=True)
 for tilt in range(31):
  for d in range(0,360 if tilt else 1,5):
   r,o,dz=config(tilt,d)
   for j in [S,P,Q]:stepat(j,-340+o[2],r,o[:2])
   for k in range(3):
    for g in (A,G):stepat(g[k],-340+dz[k])
    for title,a,b in [('plate',G[k],P),('post',G[k],S),('ball except rods',A[k],Q)]:check(title+str(k),a,b,(tilt,d),tilt in [0,15,30] or tilt>27)
   count+=1
   sw.append((tilt,d,*list(dz),*list(np.sum((pose(tilt,d)[2]-bflat)[:,:2]*DIR,axis=1))))
  if tilt%5==0:print(tilt,count,errors,mins,flush=True)
 for i in range(3):print('travel',i,np.min(np.array(sw)[:,i+5]),np.max(np.array(sw)[:,i+5]))
if __name__=='__main__':
 L=inputs(sys.argv[1])
 stat(L)
 sweep(L)
