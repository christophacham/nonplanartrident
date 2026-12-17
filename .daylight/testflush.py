exec(open('../.daylight/flush.py').read().split('for op in (0,1)')[0])
from trimesh.collision import CollisionManager
cams=tm.collision.CollisionManager()
for i,(name,v,f,c) in enumerate(camgroup):cams.add_object(str(i),tm.Trimesh(v,f,process=False))
still=tm.collision.CollisionManager()
for j in range(9):
 v,f=tess(cq.Shape.importBrep('../.work-braid/'+str(j)+'.brep'))
 still.add_object(str(j),tm.Trimesh(v,f,process=False))
mount=tri(*fuse([(v,f) for k in cfg for _,v,f,_ in read('id72/r7/'+k)[:7]]))
for op in [0,1]:
 rows=[]
 for s in 'LRF':
  geom=railkit(s,op);rows+=geom
  v,f=fuse([(a,b)for a,b,c in geom]);m=tm.Trimesh(v,f,process=False)
  if op==1:
   p,r=__import__("id72.positions",fromlist=["axes"]).axes("G");q=(v-p)@r;print("G upper clearance",s,(q[:,1]+q[:,2]*1.575/4.35).min())
  print(op,s,'bounds',m.bounds.flatten().round(2),'camgap',cams.min_distance_single(m),'braid',still.min_distance_single(m))
  if s=='L':
   pts=wire[((wire>=v.min(0)-2)&(wire<=v.max(0)+2)).all(1)]
   print('cpap',tm.proximity.closest_point(m,pts[::9])[1].min())
 installed(rows);sc=ray.scene['accent']
 for ck,(p,a,b,fl) in cfg.items():
  p=np.array(p);hit=[]
  for q in [grid,bed]:
   rr=cast(sc,np.broadcast_to(p,q.shape),q-p);hit.append(int(((rr['primID']>=0)&(rr['tfar']<1)).sum()))
  camera=(*axes(p,a,b),np.degrees(2*np.arctan(2.8/fl)))
  p,r,F=project(*camera);yy,xx=np.mgrid[0:540,0:960]
  vec=np.c_[((xx.ravel()+.5)/480-1)*F[0],(1-(yy.ravel()+.5)/270)*F[1],np.ones(xx.size)]@r
  rr=cast(sc,np.broadcast_to(p,vec.shape),vec)
  ix=np.where(rr['primID']>=0)[0];d=vec[ix]
  if len(ix):
   good=np.ones(len(ix),bool)
   for bvh in [mount,fixed]:good&=cast(bvh,np.broadcast_to(p,d.shape),d)['tfar']>rr['tfar'][ix]
   ix=ix[good]
  print(ck,hit,'pixels',len(ix),flush=True)
  if ck=='C':
   ray.D['kit']=mesh([(v,f,col)for nm,v,f,col in read('id72/r7/C')[:7]+camgroup[36:]])
   ray.scene['kit']=tri(*ray.D['kit'])
   ray.render(camera,960,540).save(w/('camtight%d2.png'%op))
   ray.D['kit']=mesh([(v,f,c)for n,v,f,c in camgroup]);ray.scene['kit']=ray.static['kit']
 ray.scene.pop('head');ray.scene.pop('beam')
 ray.scene.pop('beam',None);ray.scene.pop('head',None);render('inside%d'%op,([-195,354,-210],[-195,90,-39],91),1430,840)
 render('end%d'%op,([-243,299,-128],[-389,247,-44],48),1190,600)
 render('angle%d'%op,([-116,277,-170],[-390,183,-47],62),1170,610)
