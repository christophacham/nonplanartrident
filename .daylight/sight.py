from base import *
from id72.positions import setup as cfg
import cadquery as cq,json,sys
exec(Path("../.daylight/fit.py").read_text().split("def routes")[0].replace("options.json","../.daylight/options.json"))
folder=Path('../outputs/R2 250/Daylight installed')
rows=[];names=[];counts=[]
for g,k,t,c in cq.Assembly.load(str(folder/'80 Wired assembly.step')):
 v,f=g.moved(t).tessellate(.015,.18)
 rows.append((np.array([x.toTuple()for x in v]),np.array(f)));names.append(k.split('/')[-1]);counts.append(len(f))
lamp=tri(*fuse(rows));tags=np.repeat(names,counts)
print(names)
cams7={k:read('id72/r7/'+k) for k in cfg}
geom=[(v,f) for c in cams7.values() for n,v,f,_ in c[:7]]
mount=tri(*fuse(geom))
led=[]
for k,(c,R) in configs.items():
 led+= [(k,c+np.array([x,y,.41])@R,R[-1]) for x,y in json.load(open('../.daylight/pcb.json'))['270']['LED']]
def rays(p,x):
 q=cast(lamp,np.broadcast_to(p,x.shape),x-p)
 return (q['primID']>=0)&(q['tfar']<.999999)
P=np.vstack([np.c_[np.mgrid[-320:-69:2,30.8:281:2].reshape(2,-1).T,np.full(126*126,z)] for z in [-205.65,-285,-400]])
noz=np.c_[np.mgrid[-320:-69:1,30.8:281:1].reshape(2,-1).T,np.full(251*251,-205.7)]
def test(k,fl):
 p,a,b,_=cfg[k];p,r,F=project(*axes(p,a,b),np.degrees(2*np.arctan(2.8/fl)))
 for name,Q in [('nozzle',noz),('bed',P)]:
  pr=(Q-p)@r.T;sel=np.all(abs(pr[:,:2])<=pr[:,2:]*F,axis=1);hit=rays(p,Q)
  if fl!=2.8:print(k,name,hit.sum(),'of',len(Q),sum(sel&hit),'in field')
 h,w=1080,1920
 yy,xx=np.mgrid[0:h,0:w]
 d=np.c_[((xx.ravel()+.5)*2/w-1)*F[0],(1-(yy.ravel()+.5)*2/h)*F[1],np.ones(h*w)]@r
 q=cast(lamp,np.broadcast_to(p,d.shape),d)
 j=np.flatnonzero(q['primID']>=0)
 def blocked(sc,o):return cast(sc,np.broadcast_to(p-o,d[j].shape),d[j])['tfar']<q['tfar'][j]
 alive=~(blocked(fixed,0)|blocked(mount,0))
 vis=alive&~(blocked(beam,0)|blocked(headsGeo['4010'],0))
 i=j[alive]
 import collections
 L=np.array([x for key,x,n in led]);N=np.array([n for key,x,n in led])
 xyz=(L-p)@r.T;v=np.all(abs(xyz[:,:2])<xyz[:,2:]*F,axis=1)&((N*(p-L)).sum(1)>0)
 clear=visible(fixed,np.broadcast_to(p,L.shape),L-p)&visible(mount,np.broadcast_to(p,L.shape),L-p)&~rays(p,L)
 print(k,fl,'raw',len(j),'visible',len(i),'centre',vis.sum(),'parts',collections.Counter(tags[q['primID'][i]]).most_common(8),'LEDs',collections.Counter(key for (key,x,n),ok in zip(led,clear&v)if ok),'fraction',len(i)*100/w/h,'bounds',np.array([i%w,i//w]).min(1) if len(i) else '-',np.array([i%w,i//w]).max(1) if len(i)else '-',flush=True)
 np.savez('../.daylight/mask'+k+str(fl),i=i,center=j[vis],v=v&clear)
for k in cfg:
 for fl in [cfg[k][-1],2.8]:test(k,fl)
