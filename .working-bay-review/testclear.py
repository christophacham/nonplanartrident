from basic import *
import itertools
dest=Path('../.working-full')
reference=json.load(open(dest/'real.json'));info={v[0]:k for k,v in reference.items()}
z=zipfile.ZipFile(Path.home()/'Downloads'/'R2 full routing - 65 check.zip')
rangebox=lambda lo,hi:tr.creation.box(np.subtract(hi,lo)).apply_translation(.5*np.add(hi,lo))
# service-side access boxes from the closed connectors down another 17 mm
def body(m,z=17,edge=0.7):
 a,b=m.bounds;return rangebox([a[0]+edge,a[1]+edge,a[2]-z],[b[0]-edge,b[1]-edge,a[2]-.015])
def manager(v):
 t=tr.collision.CollisionManager()
 for n,m in v.items():t.add_object(n,m)
 return t
proposed={s:tr.load(s+'.stl')for s in ['saddle','dc_a','dc_b','tie_a','tie_b']}
groups={'original':{k:obj(k)for k in corner},'trial':proposed,'sweep':{k:body(obj(k))for k in conns},'sweepDC':{k:body(proposed[k],17,2.4)for k in ['dc_a','dc_b']},'DCwire':{k:rangebox([x-14,38.25,-526.9],[x+14,58.25,-522.45])for x,k in [(-137.06,'dc_a'),(-104.1,'dc_b')]}}
for tag,items in groups.items():
 if tag in ['sweep','sweepDC','DCwire']:
  for k,a in items.items():
   for n,(v,faces)in data.items():
    if (v.max(0)<a.bounds[0]).any() or (v.min(0)>a.bounds[1]).any() or n in corner:continue
    b=obj(n);inter=vol(a,b)
    if inter>.00005:print('review',tag,k,n,inter)
test={}
for tag,items in groups.items():
 b=np.array([a.bounds for a in items.values()])
 test[tag]=manager(items),b[:,0].min(0)-7,b[:,1].max(0)+7
res={g:[]for g in groups}
for i,f in enumerate(z.namelist()):
 name=info.get(f,f.split(' - ',1)[1][:-4])
 if f in info:
  if name.startswith('H') or name.startswith('EX'):continue
 t=np.frombuffer(z.read(f),dtype='3f,(3,3)f,u2',offset=84)['f1']
 lo=t.min((0,1));hi=t.max((0,1));top=bottom=None
 for tag,(cm,L,U)in test.items():
  if np.any(lo>U)or np.any(hi<L):continue
  if bottom is None:bottom=t.min(1);top=t.max(1)
  mm=t[((bottom<U)&(top>L)).all(1)]
  if not len(mm):continue
  mesh=tr.Trimesh(mm.reshape(-1,3),np.arange(mm.size//3).reshape(-1,3),process=False)
  gap,part=cm.min_distance_single(mesh,return_name=True)
  if gap<7:res[tag].append((round(gap,3),part,name))
for tag,t in res.items():print(tag,sorted(t)[:9],flush=True)
Path('clear.json').write_text(json.dumps(res))
