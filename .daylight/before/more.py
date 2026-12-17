from base import *
import trimesh as tm,json
from trimesh.collision import CollisionManager
w=Path('../.daylight')
stations={}
def add(k,c,axis,d,deg):
 a=np.eye(3)[axis];n=np.cos(np.radians(deg))*np.array(d)+np.sin(np.radians(deg))*np.array([0,0,-1] if axis!=2 else [0,1,0])
 stations[k]=(np.array(c),a,n,deg)
add('Front',[-195,0,-58],0,[0,1,0],45)
add('Brow',[-195,-32,-105],0,[0,1,0],32)
add('Rear',[-195,390,-60],0,[0,-1,0],35)
add('Bridge',[-195,196,110],0,[0,1,0],90)
add('Deck',[-195,0,-479],0,[0,1,0],-40)
add('Back rail',[-195,365,-133],0,[0,-1,0],22)
add('Beam',[-195,231,-177],0,[0,-1,0],60)
for i,s in enumerate(['L','R']):
 x=[-390,0][i];d=[1-2*i,0,0]
 add(s+' top',[x,195,-58],1,d,40)
 add(s+' offset',[x-20*d[0],163,-72],1,d,35)
 add(s+' window',[x-34*d[0],195,-188],1,d,10)
 add(s+' inside',[x+22*d[0],195,-68],1,d,40)
 add(s+' post',[x+20*d[0],0,-305],2,d,45)
 add(s+' rear post',[x+20*d[0],365,-305],2,d,-45)
 add(s+' tail',[x-32*d[0],345,-295],2,d,-40)
 add(s+' duct',[x+23*d[0],188,-222],1,d,0)
stations={}
for z in [-54,-65]:
 for x in [-414,-424]:add('Wing'+str(x)+str(z),[x,157,z],1,[1,0,0],35)
add('Visor',[-195,-10,-63],0,[0,1,0],42)
add('Drop',[-195,0,-82],0,[0,1,0],40)
add('Spool side',[0,165,-65],1,[-1,0,0],35)
json.dump({k:[c.tolist(),a.tolist(),n.tolist(),deg] for k,(c,a,n,deg)in stations.items()},open(w/'options.json','w'))
v,f=D['fixed'];static=fuse([(v,f),*src]);wire=np.load(w/'wire2.npy')
def span(v,f,low,high):
 p=v[f,:3];return p.min(1)+low,p.max(1)+high
sweeps=[span(*D['beam'],[0,-122.451,0],[0,127.549,0])]
for h in ['4010','cpap']:
 sweeps.append(span(*fuse([(v,f)for _,v,f in heads[h]]),[-125,-122.451,0],[125,127.549,0]))
bed=read('pbed-select')
print('bed',[(k,bounds(v))for j,k,v,f,c in bed[:3]],flush=True)
print('wire',wire.shape,flush=True)
def gap(p,lo,hi):
 a,b=p;return np.linalg.norm(np.maximum(np.maximum(a-hi,lo-b),0),axis=1)
p=span(*static,0,0)
for k,(c,a,n,deg)in stations.items():
 R=np.stack([a,np.cross(n,a),n],1);T=np.eye(4);T[:3,:3]=R;T[:3,3]=c
 def box(l):return tm.creation.box([l+16,13,10],transform=T)
 lo,hi=box(370).bounds
 v,f=static;ff=f[gap(p,lo,hi)<26];sc=CollisionManager()
 if len(ff):
  m=tm.Trimesh(v,ff,process=False);m.remove_unreferenced_vertices();sc.add_object('fixed',m)
 pts=(wire[((wire>lo-30)&(wire<hi+30)).all(1)]-c)@R
 sp=[(x[q],y[q])for x,y in sweeps for q in [gap((x,y),lo,hi)<30]]
 for l in [270]:
  b=box(l);g=[min(25,sc.min_distance_single(b))if len(ff)else 25,*[gap(t,*b.bounds).min(initial=25.)for t in sp],np.linalg.norm(np.maximum(abs(pts)-[(l+16)/2,6.5,5],0),axis=1).min(initial=25.)]
  print(k,l,*[round(float(z),1)for z in g],flush=True)
