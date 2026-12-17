from inspection import *
from local import *
from inspection import save,load
def extract(k):
 if Path(k+'-body.pkl').exists():return load(k+'-body')
 if k=='Nebula':
  m=tm.load('../.working-dd15/hot18/stock55.stl').apply_translation([0,0,-94])
 elif k=='Orbiter':
  m=tm.util.concatenate([msh(read('orbdirect'+str(i)+'.brep'),.075) for i in [0,3,4,5,6,7,8,28,29,30,*range(36,60)]]).apply_translation([1.437,7.855,10.303])
 else:
  mini=k=='Mini'
  name='../.drive-review/sherpa' if mini else 'micro'
  m=tm.util.concatenate([msh(read(name+'direct'+str(i)+'.brep'),.075) for i in [0,2,11,12,14,15,17,19,*range(36,51 if mini else 49)]])
  m.apply_translation([-4.3,13.5,-6]).apply_transform(tm.transformations.rotation_matrix(np.pi/2,[1,0,0]))
 save(k+'-body',m)
 return m
def refs():
 h=loadhead('head')
 mov=loadmesh('rack','moving')
 fr=loadmesh('rack','frame')
 return {n:bvh(o) for n,o in [('header',h[0][2]),('duct',combine([h[35],h[38]])),('receiver',h[19][2]),('latch',combine(h[29:35])),('cradle',combine(mov[37:49])),('beam',mov[100][2]),('shaft',fr[88][2].copy().apply_translation([0,-64,-198]))]}
def hit(a,b,x,y,z):
 a.setTranslation(np.array([x,y,z],float))
 return fcl.collide(a,b,fcl.CollisionRequest(),fcl.CollisionResult())>0
def test(m,f,z):
 def chk(k,x=0,y=0,t=0):
  return hit(m,f[k],x,y,z+t)
 s=[k for k in f if chk(k)]
 for k in ['header','duct','receiver','latch']:
  if k not in s and any(chk(k,0,-y)for y in range(2,65,2)):s.append(k+'-in')
  if any(chk(k,x,-y)for x in [-60,60]for y in range(0,65,2)):s.append(k+'-nbr')
 if 'shaft' not in s and any(chk('shaft',0,0,-t)for t in range(1,36)):s.append('shaft-up')
 return s
keys=['Nebula','Orbiter','Micro','Mini']
if __name__=='__main__':
 f=refs()
 for k in keys:
  a=extract(k)
  print(k,'box',a.bounds.flatten().round(2),a.extents.round(3),len(a.faces),flush=True)
  for r in range(0,360,90):
   b=bvh(a.copy().apply_transform(tm.transformations.rotation_matrix(np.radians(r),[0,0,1])))
   for z in [74.5,85.,95.]:
    print(k,r,z,' '.join(test(b,f,z)),flush=True)
