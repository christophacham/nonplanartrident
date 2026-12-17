from cartridge import *
from check import *
import csv,itertools
p=pickle.load(open('groups.pkl','rb'))
def group(*keys):
 return [g for k,v in p.items() if k in keys for g in v]
rows=[]
def corridor(tag,env,point,d,r,h=32):
 # Reduced tool cylinders from the head face toward the approach side.
 v=np.asarray(d);a=Group();a.pin('drive',gold,point+v*.1,point+v*h,r)
 env=Group([i for i in env if 'HC4' not in i[0] and not ((i[0].startswith('M2') or i[0].startswith('PCB M3')) and np.linalg.norm(i[2].bounds.mean(0)[[0,1 if d[2] else 2]]-np.asarray(point)[[0,1 if d[2] else 2]]) <.1)])
 m=cm(env);q=cm(a);z,n=q.min_distance_other(m,return_names=True)
 rows.append([tag,*point,*d,r,h,round(z,5),n[1]])
 print(tag,point,round(z,4),n[1],flush=True)
for x,y in itertools.product([-5.656854,5.656854],repeat=2):
 corridor('ALPS before gearbox',group('Mount'),[x,y,71.05],[0,0,1],1.17)
for x,z in [(-6.75,69.8),(6.75,69.8),(-9,78),(9,78),(-8.6,96)]:
 corridor('Backplate on bench',group('Mount','Feed drive'),[x,17.95,z],[0,1,0],1.17)
for x in [-11.45,11.45]:
 corridor('Fan yoke',group('Mount','Feed drive','Heatsink cooling','ALPS board'),[x,-16.2,76.1],[0,-1,0],.89)
for x,z in itertools.product([-10,10],[38.5,58.5]):
 corridor('2510 housing',group('Heatsink cooling'),[x,-31.7027,z],[0,-1,0],1.17)
corridor('PCB retainer',group('ALPS board','Feed drive','Heatsink cooling'),[5,-17.2,84.9],[0,-1,0],1.46)
with open(folder/'C2 - Screw access.csv','w') as f:
 w=csv.writer(f); w.writerow(['Stage','X mm','Y mm','Z mm','Driver X','Driver Y','Driver Z','Driver radius mm','Tool reach mm','Min mesh gap mm','Closest object']);w.writerows(rows)
