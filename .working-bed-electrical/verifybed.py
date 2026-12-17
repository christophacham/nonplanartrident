from plan import *
import itertools
from scipy.interpolate import CubicSpline
from scipy.spatial.distance import pdist
import json
data=list(csv.DictReader(open('29B Bed paths.csv')))
toplist=[np.array([[float(t[x])for x in 'XYZ'] for t in data if t['ID']==k and t['Frame']=='Plate']) for k in ids]
fields=['level','saved','tilted']
measure=np.array([[18.831,78.531,69.562,152.405,751.365,763.034,732.813,722.851,722.131],[18.831,78.531,69.562,152.405,750.425,759.737,737.625,719.336,720.705],[18.831,78.531,69.562,152.405,749.168,755.993,741.067,716.957,720.858]])
def length(Q):return np.linalg.norm(np.diff(Q,axis=0),axis=1).sum()
check=len(ids)
assert len(toplist)==9
allPlate=[bendSamples(p,r)for p,(_,r,_)in zip(toplist,plate)]
import cadquery as cq
source=Path('../outputs/R2 250/T-frame/Source/base.py').read_text()
exec('def exactExit('+source.split('def bends(')[1].split('def tube(')[0].replace('rad=length/math.tan(t)','rad=[0,1.14,1.19][i] if i<=2 else length/math.tan(t);length=rad*math.tan(t)'))
allPlate[4]=np.vstack([np.array([e.positionAt(t).toTuple()for t in np.linspace(0,1,math.ceil(e.Length()/.15)+1)]) for e in exactExit(toplist[4],.6)])
print('Plate spacing' ,min(cKDTree(allPlate[i]).query(allPlate[j])[0].min()-plate[i][1]-plate[j][1]for i,j in combinations(range(9),2)))
overall=[]
for n,(a,d,l) in enumerate([(0,330,0),(15,330,0),(25,330,-30)]+[(a,d,l)for a in [5,15,25,30] for d in range(0,360,30) for l in [-65,0]]):
 R,O,H=base.placed(a,d,l); pp,ww,L=frames(R,O,H)
 q=[sample(w,.29) for w in ww.transpose(1,0,2)]
 trees=[cKDTree(w)for w in q];spine=cKDTree(sample(pp,.13))
 gap=min(trees[i].query(q[j])[0].min()-rads[i]-rads[j]for i,j in combinations(range(5),2))
 outside=max(spine.query(w)[0].max()+r for w,r in zip(q,rads))
 overall.append([a,d,l,round(gap,4),round(3.96-outside,4),round(L,3)])
 if n<3:
  lengths=[length(x)for x in allPlate]
  for j,i in enumerate(indices):
   pts=toplist[i].copy()
   pts[-1,1]+=14
   p=np.array(tails[j][2]);p[0,2]+=7.2
   lengths[i]+=length(q[j])+14+length(bendSamples(tails[j][2],rads[j]))+7.2
  print(fields[n],np.round(lengths,2),'delta',np.round(measure[n]-lengths,2),flush=True)
print('Guide study',len(overall),np.min(np.array(overall)[:,3:5],axis=0))
with open('Sleeve samples.csv','w',newline='')as f:
 w=csv.writer(f);w.writerow(['Tilt deg','Downhill heading deg','Centre lift mm','Min jacket spacing mm','Min sleeve gap mm','Guide polyline length mm']);w.writerows(overall)
