from p77 import *
from wirecheck76 import profile,fil,jacket
from probe import *
from fit import cmap,margin,CollisionManager
from check74 import geocache
import show74 as sh
from show74 import show,cols,Image,ImageDraw,ImageFont
geocache()
fixed.pop('32_0',None)
rec=pickle.load(open('v76/kit.pkl','rb'))
module={k:tm.Trimesh(v,f,process=False)for k,v,f,c in rec if k.startswith('EZON')}
lead={k:tm.Trimesh(v,f,process=False)for k,v,f,c in rec if not k.startswith('EZON')}
p,r=profile();route,_=fil(p,r);lead['NC76']=jacket(route-np.array([-195.004,153.251,-204.809]))
cols.update({k:c for k,v,f,c in rec})
cols.update({'NC76':'08bab7','EZON Optical glass':'086b80'})
def read(k):
 t=pickle.load(open(work/(k+'.pkl'),'rb'))
 cols.update({name:color for name,q,color,d in t})
 return {name:q for name,q,color,d in t},{name:d for name,q,color,d in t}
def bodies(k,step=0,plate=True):
 m,s=read(k);m.pop('Socket'if plate else 'Plate')
 m={n:a.copy().apply_translation(s[n]*step)for n,a in m.items()}
 # module seats axially in A and B, radially in C
 move={'A':-13*D,'B':-13*D,'C':U*8}[k]*step
 m.update({n:a.copy().apply_translation(move)for n,a in module.items()})
 return m if step else m|lead
def report():
 hh={k:cmap(fixed|m)for k,m in [('CPAP',air),('4010',fan)]}
 d=tm.util.concatenate(list(module.values()))
 l=tm.util.concatenate(list(lead.values()))
 for k in 'ABC':
  print('variant',k,flush=True);m,shift=read(k)
  m.pop('Plate');parts=tm.util.concatenate(list(m.values()))
  for label,cm in hh.items():print(label,cm.min_distance_single(parts,return_name=True))
  print('tilt',margin(parts),flush=True)
  cm=CollisionManager()
  for key,g in m.items():
   for tag in cm._objs.keys():
    if np.min(np.minimum(g.bounds[1],m[tag].bounds[1])-np.maximum(g.bounds[0],m[tag].bounds[0]))<=.0001:continue
    if cmap({tag:m[tag]}).in_collision_single(g):
     a,b=[cq.Shape.importBrep(str(work/(k+t+'.brep')))for t in (tag,key)]
     i=a.intersect(b).Volume()
     if i>1e-6:print('overlap',key,tag,i,flush=True)
   cm.add_object(key,g)
  for piece,msh in [('device',d),('wire',l)]:
   print(piece,cm.min_distance_single(msh,return_name=True),cm.in_collision_single(msh,return_names=True),flush=True)
  for name,v in module.items():
   if cm.in_collision_single(v):print('Check contact',name,cm.min_distance_single(v,return_name=True))
  seat=cmap({'body':m['Socket']})
  axis=-D if k!='C' else U
  path=[seat.min_distance_single(d,transform=tm.transformations.translation_matrix(axis*t)) for t in np.arange(0,14,.125)]
  print('Board insertion',min(path),flush=True)
  for name,g in m.items():
   if not name.startswith('M2'):continue
   pos={'A':[-4.10,5.04,3.16],'B':[-6.48,0,1.72],'C':[(-1 if name.endswith('L')else 1)*6.15,3.91,3.52]}[k]
   base=P+pos[0]*X+pos[1]*U+pos[2]*D
   direction={'A':-X,'B':-D,'C':U}[k]
   driver=tm.creation.cylinder(radius=1.48,segment=[base+2.01*direction,base+33*direction])
   print(name,'driver cover only',seat.min_distance_single(driver),'installed',[(s,mm.min_distance_single(driver,return_name=True))for s,mm in hh.items()])
  print('====',flush=True)
if __name__=='__main__':report()
