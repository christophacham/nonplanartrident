import numpy as np, trimesh as tr,sys
from manifold3d import Manifold,Mesh
m=tr.load(sys.argv[1]+'.stl')
v=np.stack([m.vertices[:,0],m.vertices[:,2]+520,10-m.vertices[:,1]],axis=1)
body=Manifold(Mesh(np.array(v,dtype=np.float32),np.array(m.faces,dtype=np.uint32)))
print(body.status(),body.volume())
n=round(np.max(v[:,2])*5)
rates=[.215,.26,.39,1,2,4,10]
totals=np.zeros(len(rates))
islands=[];bad=[];agg={}
for i in range(n):
 h=.1+.2*i
 s=body.slice(h).simplify(.002)
 if i==0:print('base',s.area(),s.bounds(),len(s.decompose()))
 else:
  for t in s.decompose():
   if t.area()>.02 and (t^last).area()<.0001:
    islands.append((i+1,round(h,1),round(t.area(),2),np.round(t.bounds(),1)))
  for j,d in enumerate(rates):
   nogo=s-last.offset(d,quality=12)
   totals[j]+=nogo.area()
   if j==1 and nogo.area()>.015:
    for r in nogo.decompose():
     if r.area()<.01: continue
     a,b,c,e=r.bounds();p=(int((a+c)*.025),int((b+e)*.025))
     if p not in agg: agg[p]=[0,0,0,0,[]]
     l=agg[p];l[0]+=r.area();l[1]+=1
     if r.area()>l[2]:l[2:]=[r.area(),h,[a,b,c,e]]
   if j==2 and nogo.area()>.02:bad.append((h,nogo.area(),nogo.bounds()))
   if nogo.area()<.001:break
 last=s
print('unsupported mm2',np.round(totals,2),'for offsets',rates,'islands',len(islands),'exits',len(bad))
for l in islands[:12]:print('island',*l)
for p,(tot,num,mx,h,b) in sorted(agg.items(),key=lambda x:-x[1][0])[:24]:print('zone',p,round(tot,1),num,'max',round(mx,2),round(h,1),np.round(b,2))
