from review import *
import csv
from itertools import combinations
H=head()
def addm(a,k,m):a.add_object(k,m)
manager=tm.collision.CollisionManager()
top=[]
for i,n,c,b,m in pickle.load(open('../.working-dd15/hw/10.pkl','rb')):
 if (b[5]>-115 and b[2]<-10 and b[0]<-4 and b[1]<400 and b[4]>10):
  if i in range(193,272):continue
  addm(manager,str(i),m);top.append(i)
import cadquery as cq
s=cq.importers.importStep(str(next(Path('../outputs/R2 250/Crossbow M3 option/Main').glob('*.step')))).val()
v,f=s.tessellate(.02,.12);manager.add_object('39E',tm.Trimesh(np.array([p.toTuple() for p in v]),np.array(f)))
# test possible new run for contacts with the full parked dock, upper frame, moving head and 3D envelopes
allP=[]; rows=[];allh=[];allc=[]
for k in range(-1,121):
 a,n,q,st=choose(k)
 xy,h,c=state(k);r=np.load(n)
 if 'h'in r:h,c=r['h'],r['c']
 p=W@q
 tube=pipe(p[::4]);g,id0=manager.min_distance_single(tube,return_name=True)
 hd=evals(k,q,H)
 # saddle envelope based on centreline and cable-side tabs
 tab=np.array([74.44,166.44,258.42,477.37])
 segs=seg(h);tube_tree=cKDTree(p)
 ring=tube_tree.query(h[np.min(np.abs(segs[:,None]-tab),axis=1)<4.05])[0].min()-13.5
 tip=sample(h,tab);x=np.array([np.argmin(np.abs(seg(c)-len0))for len0 in [132.,223.,316.,519.]])
 if k==-1:x=np.array([np.argmin(norm(c-loc,axis=1)) for loc in tip])
 else:
  x=np.round(np.array([22,37,52,85])/88.*(len(c)-1)).astype(int)
 tabgap=tube_tree.query(np.vstack([c[i-6:i+7]for i in x]))[0].min()-7.3
 line=tube_tree.query(np.vstack([np.linspace(v,c[i],10) for v,i in zip(tip,x)]))[0].min()-7.3
 rows.append([k,*(xy+[125,122.451]),*st[:6],hd,g,ring,tabgap,line,seg(h)[-1],seg(c)[-1]])
 if min(hd,g,ring,tabgap,line,st[4],st[5])<.5:print(k,'frame',id0,'data',np.round(rows[-1],2).tolist(),flush=True)
 allP.append(p);allc.append(fine(c,700));allh.append(fine(h,700))
np.savez_compressed('poses.npz',p=allP,h=allh,c=allc)
print('min',np.min(rows,0).round(3),'max',np.max(rows,0).round(3))
with open('Travel.csv','w')as stream:
 out=csv.writer(stream);out.writerow(['Pose (-1 saved)','Bed X','Bed Y','Flex spline length','Min radius','Peak Z','Lowest Z','PTFE to CPAP','PTFE to cable','PTFE to head above collet','PTFE to upper frame and parked 39E','PTFE to clip rings','PTFE to clip cable tabs','PTFE to clip webs','Hose moving length','Loom moving length'])
 out.writerows(np.round(rows,3))
