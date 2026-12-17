from arm import *
from trimesh.collision import CollisionManager
import csv
D=pickle.load(open('../../.feed43/motion/corner/render.pkl','rb'))
print(D.keys())
rev=sys.argv[1]
boxes={}
for key in ['head','beam']:
 v,f=D[key];q=v[f,:3]
 boxes[key]=(q.min(1)+[-125 if key=='head'else 0,-122.451,0],q.max(1)+[125 if key=='head'else 0,127.549,0])
duct=tm.load('../../.work-bed-select/revised/40B Duct - print two.stl')
duct.vertices=((duct.vertices-[294.5,96,9])[:,[2,1,0]]*[1,1,-1]+[-390,181,-500])*[-1,-1,1]+[-390,362,0]
base=pickle.load(open('../../.working-dd15/hw/10.pkl','rb'))
led=Path('../../outputs/R2 250/Daylight installed')
lamps=[tm.Trimesh(*tess(g)) for g in cq.importers.importStep(str(led/'80 Wired assembly.step')).solids().vals()]
wire=[]
last={}
for row in csv.DictReader(open(led/'80 Channels.csv')):
 p=np.array([float(row[a])for a in 'XYZ']);key=row['ID']
 if key in last:wire.append(tm.creation.cylinder(radius=float(row['OD'])/2,segment=[last[key],p]))
 last[key]=p
def dist(u,lo,hi):return np.linalg.norm(np.maximum(0,np.maximum(lo-u.max(0),u.min(0)-hi)),axis=-1)
for k in 'GFCE':
 rec=pickle.load(open(rev+'/'+k+'.pkl','rb'));allv=np.vstack([v for name,v,f,c in rec]);kit=CollisionManager()
 for name,v,f,c in rec:kit.add_object(name,tm.Trimesh(v,f,process=False))
 print(k,allv.min(0).round(2),allv.max(0).round(2))
 for key,(lo,hi)in boxes.items():
  print(key,min((round(dist(u,lo,hi).min(),2),name)for name,u,ff,c in rec))
 print('cooler',kit.min_distance_single(duct,return_name=True))
 for cat,arr in [('light',lamps),('wire',wire)]:
  print(cat,min((*kit.min_distance_single(m,return_name=True),j)for j,m in enumerate(arr)if dist(allv,*m.bounds)<700))
 for i,n,c,b,m in base:
  if i in (477,478,479,480) or dist(allv,*m.bounds)>20:continue
  d,obj=kit.min_distance_single(m,return_name=True)
  if d<12:print(i,n[-30:],round(d,3),obj)
 print('',flush=True)
