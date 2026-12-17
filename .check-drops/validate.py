from recheck import *
from calcs import *
from scipy.spatial import cKDTree
root=src.parent/'Direct cable drops'
old=list(csv.reader(open(next(src.glob('68*')))))
revised=list(csv.reader(open(next(root.glob('68*')))))
live=[436.5,439.548,527.78,515.843,427.151,421.741,520.617,547.052,143.444,141.241,383.224,413.343]
comp=list(csv.reader(open(root/'Route comparison.csv')))
for q in comp[1:]:
 v=live[cross[8:].index(q[0])];assert abs(float(q[4])-v)<.2;q[4]=str(v);q[5]=str(round(float(q[3])-v,1))
comp[0][4]='Onshape 65 length mm'
with open(root/'Route comparison.csv','w') as f:csv.writer(f).writerows(comp)
wires={};rad={}
for k in ids:
 rows=[r for r in revised if r[1]==k]
 before=[r for r in old if r[1]==k]
 if k not in cross[8:]:assert rows==before
 assert rows[-1][6:9]==before[-1][6:9] or np.allclose(np.array(rows[-1][6:9],float),np.array(before[-1][6:9],float))
 rad[k]=float(rows[0][3])*.5;wires[k]=rounded(np.array([r[6:10]for r in rows],float),.095)
for k in cross[8:]:
 p=wires[k];valid=p[(p[:,2]>=(-508 if k[0]=='R' else -503))&(p[:,2]<=-500)]
 print(k,len(valid),np.ptp(valid[:,:2],axis=0),flush=True)
 assert np.ptp(valid[:,:2],axis=0).max()<.002
for i in [1,2]:
 import cadquery as cq
 solids=cq.importers.importStep(str(next(root.glob('0%d*.step'%i)))).solids().vals()
 print(i,len(solids),[a.isValid()for a in solids],flush=True)
 assert all(a.isValid()for a in solids)
