from show74 import *
import show74 as sh
from inner75 import D,P,tip,mount,bb,out
from check74 import geocache
rec=pickle.load(open('preview75/light.pkl','rb'))
body={k:tm.Trimesh(v,f,process=False) for k,v,f,c in rec}
added=body.pop('Socket')
assembly=body;sh.assembly=assembly
del fixed['32_0']
brief={n:v for n,v in assembly.items()if not n.startswith(('Lead','Flex'))}
def separated(amt=1):
 res={}
 for n,v in brief.items():
  shift=[0,0,0]
  if n=='Keeper':shift=np.array([11,0,0])*amt
  if n.startswith('EZON'):shift=-D*12*amt
  res[n]=v.copy().apply_translation(shift)
 return res
cols.update({'Red faceplate':'e42e19','Keeper':'23343d','Socket':'e33520'})
def geom():
 geocache()
if __name__=='__main__':
 geom()
 from fit import cmap,margin
 v=tm.util.concatenate([added]+[m for k,m in assembly.items()if k!='Red faceplate'])
 print('margin',margin(v))
 for name,k in [('CPAP',air),('4010',fan)]:
  m=cmap({a:b for a,b in (fixed|k).items()});print(name,m.min_distance_single(v,return_name=True))
 for n,m in assembly.items():
  if n=='Red faceplate':continue
  c=tm.collision.CollisionManager();c.add_object(n,m)
  if c.in_collision_single(added):print('Overlap?',n,c.min_distance_single(added))
  if n!='Keeper'and c.in_collision_single(assembly['Keeper']):print('grip?',n)
 sc=scene(fixed|air|{k:v for k,v in assembly.items()if k!='EZON Optical glass'})
 t,n=shoot(sc,np.array([P]),np.array([-D]));print('aim',t,n,P-t*D-tip)
 print('norm',D)
