from prepare import *
from checkhex import pull
import shapely as sh
from shapely.geometry import Point,LineString
def layer(m,z):
 p=m.section([0,0,1],[0,0,z])
 return [LineString(v[:,:2]) for v in p.discrete]
def rings(m,z,pts,r):
 lines=layer(m,z)
 for x,y in pts:
  c=Point(x,y)
  s=min(lines,key=lambda t:t.distance(c))
  ds=np.linalg.norm(np.array(s.coords)-[x,y],axis=1)
  assert abs(ds-r).max()<.009,(x,y,z,ds.min(),ds.max(),r)
def load(n):
 z=zipfile.ZipFile(Path.home()/'Downloads/R2 deck all heat sets.zip')
 f=next(f for f in z.namelist() if ('0'+str(n)+' ') in f)
 return tr.load(io.BytesIO(z.read(f)),file_type='stl')
for i in range(1,5):
 b=tr.load('baseline%d.stl'%i);m=load(i);m.export('export%d.stl'%i)
 print('section',i,m.is_volume,len(m.split(only_watertight=False)),m.volume-b.volume,m.bounds.round(3),flush=True)
 assert m.is_volume and len(m.split(only_watertight=False))==1
 if i in [1,4]:
  print('identical mesh',m.identifier_hash==b.identifier_hash)
  assert abs(m.volume-b.volume)<.05
 if i in [2,3]:
  assert abs(m.volume-b.volume-325.45)<2
  cs=(rear+middle) if i==2 else front
  for z in [-504.02,-505.5,-507.97,-508.97]:rings(m,z,cs,2.2)
  for z in [-508.1,-508.9]:
   for x,y in cs:
    lines=layer(m,z)
    r=6-abs(z+508);loop=min([line for line in lines if line.distance(Point(x,y))>4.5],key=lambda t:t.distance(Point(x,y)))
    ds=np.linalg.norm(np.asarray(loop.coords)-[x,y],axis=1)
    assert abs(ds-r).max()<.018,(i,x,y,z,ds.min(),ds.max())
  print('Ø4.4 x 5 with continuous shoulders at',len(cs),'joints')
 if i==1:rings(m,-533.2,[(x,y) for x in [-15.75,-56.75] for y in [76.65,110.65]],2.2)
 pts={1:front+middle[1:],2:[],3:middle[:1],4:rear}[i]
 if pts:
  rings(m,-502.1,pts,1.75)
  rings(m,-500.5,pts,3.0)
 q=[r for r in pull(m) if 2<r[-1]<4.6]
 print('hex nut pockets:',len(q),flush=True);assert not q
 savepart(m,i-1)
print('PASS',flush=True)
