import numpy as np,os,sys,csv,json,base64,math,struct,io
from pathlib import Path
import cadquery as cq
import inverted as kin
from functools import lru_cache
from scipy.special import comb
r=Path(os.environ['R']);top=Path(os.environ['TOP']);out=Path(os.environ['XOUT']);ff=Path(os.environ['FF'])
def table(n):return list(csv.DictReader(open(n,encoding='utf-8-sig')))
def jsonread(n):return json.load(open(n))
cen,eyes,u=kin.geometry();stations=['FL','FR','Rear'];axis=np.eye(3);eZ=axis[2];v=np.cross(eZ,u)
def pos(t=20,h=5,l=0):
 R,O,dz,s,*_=kin.calc(t,h,l)
 result={'bed':(R,O),'fixed':(axis,np.zeros(3))}
 for k in range(3):
  X=R@u[k];Y=v[k]-(v[k]@X)*X;Y/=np.linalg.norm(Y);Q=np.array([X,Y,np.cross(X,Y)]).T@np.array([u[k],v[k],eZ])
  for n,A in [('z',axis),('eye',Q),('block',R)]:
   result[n+str(k)]=(A,eyes[k]+eZ*dz[k]-A@eyes[k])
 return result
def apply(x,m):return np.asarray(x)@m[0].T+m[1]
def seg(p,N):
 a=np.arange(len(p))[None,:];u0=np.linspace(0.,1.,N+1)[:,None]
 return ((1-u0)**(len(p)-1-a)*u0**a*comb(len(p)-1,a))@p
def ds(v):return np.linalg.norm(np.diff(v,axis=0),axis=1).sum()
exec('def controls('+(r/'T-frame/Source/build.py').read_text().split('def controls(')[1])
def sleeve(m):return lead(*m['bed'],m['z2'][1][2])
def geom(typ,i):return cq.Shape.importBrep('mesh/%s%d.brep'%(typ,i))
def extra(i):return cq.Shape.importBrep('cache/%s.brep'%i)
def oldgroups(typ):
 items=jsonread(typ+'.json')
 if typ=='lift':
  groups=table(ff/'CAD/Body groups.csv')
  for j,((n,c,b),row) in enumerate(zip(items,groups)):
   assert n.endswith('%03d'%(j+1))
   name=row['Part'];station=row['Station']
   motion=row['Motion group'];motion+=str(stations.index(station)) if motion!='bed' else ''
   layer='structure'
   if name.startswith(('Spring sheet','Flex magnet','MIC6','Bed heater')):layer='plate'
   if name.startswith('Bed fitting') or name.startswith(('MultiHead','Probe','Loom stay','Upper accessory')):layer='terminals'
   if name in ['Bed fitting R81','Bed fitting R133','Bed fitting R229','Bed fitting R234']:
    layer='local';c={'Bed fitting R81':'2787db','Bed fitting R229':'c57537','Bed fitting R133':'c57537','Bed fitting R234':'52bb57'}[name]
   if name in ['Rear Z fitting R23','Rear Z fitting R217']:layer='gap';c='e44739'
   if 'Z fork' in name:c='38506b'
   if 'Roll carrier' in name:c='119695'
   if name=='Bed fitting R20':c='284556'
   if name=='Bed fitting R147':c='263c52'
   if name in ['Bed fitting R152','Bed fitting R219','Bed fitting R165']:c='dadbd1'
   yield n,c,motion,layer,geom(typ,j)
 elif typ=='extras':
  for i,(n,c,m,layer)in {20:('Plate sleeve boot','1c535d','bed','terminals'),163:('Exit tie','727b85','bed','terminals'),223:('Exit tie','727b85','bed','terminals'),246:('05 Moving saddle','e7a344','z2','saddle'),28:('Saddle tie','587186','z2','saddle'),183:('Saddle tie','587186','z2','saddle')}.items():
   if i in (28,183,246):yield n,c,m,layer,extra(i)
 else:
  for j,(n,c,b)in enumerate(items):
   layer=typ
   if typ=='housing':
    layer='lid' if j==16 else 'tray' if j==17 else 'fixed'
    if j in (16,17):c='526579'
   yield n,c,'fixed',layer,geom(typ,j)
def extras():return list(groups('extras'))
def pack(a):
 # float32 vertices and indexed triangles grouped for the offline viewer
 result=[]
 for n,c,m,l,g in a:
  if isinstance(g,tuple):p,ids=g
  else:
   vert,ids=g.tessellate(.075,.28)
   p=np.array([v.toTuple()for v in vert])
  ids=np.asarray(ids);p=np.array(p,dtype='f')
  if not len(p):continue
  result.append([n,c,m,l,base64.b64encode(p.tobytes()).decode(),base64.b64encode(ids.astype('uint32' if len(p)>65535 else 'uint16').tobytes()).decode()])
 return result
if __name__=='__main__':
 task=sys.argv[1]
 if task=='frame':
  gsrc=(top/'.working-wire-motion/cache.py').read_text().split('import trimesh as tr,zipfile')[0]
  ns={};exec(gsrc,ns)
  items=[]
  for i in [864,889,902,926,928,955,957,991,993,1166,1169,1171,1173,1175]:
   mo=ns['mesh'](i);items.append([ns['N'][i].split(':')[0],('b3beca' if i in [864,889,902,926,957,991] else '334659'),'fixed','rails',(mo.vertices,mo.faces)])
  result=pack(items)
 else:result=pack(groups(task))
 Path(task+'.mesh').write_text(json.dumps(result,separators=(',',':')))
 print(task,len(result),sum(len(i[4])for i in result))
def groups(typ):
 from stay import updated
 if typ=='extras':
  from stay import ties
  yield from ties()
 elif typ=='lift':
  for i,row in enumerate(oldgroups('lift')):
   mod=updated(i,row)
   if mod is not None:yield mod
 else:yield from oldgroups(typ)
