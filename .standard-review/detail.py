from fit import *
p=Path('../.alps-lift/Nebula-body.pkl')
a=pickle.load(p.open('rb')) if p.is_file() else tm.load('../.working-dd15/hot18/stock55.stl').apply_translation([0,0,-94])
m=bvh(a)
f=refs()
s=[(k,x,y) for k in ['duct','header']for x in [-60,0,60]for y in ([0] if k=='duct' else [0,6])]
vals=[]
for i in [x*.25 for x in range(358)]+[89.251]:
 vals.append([i]+[dist(m,f[k],[x,-i-y,74.5]) for k,x,y in s])
with open('sweep.csv','w')as file:
 b=csv.writer(file);b.writerow(['withdrawal_mm']+[f'{k}_offsetX{x}_rearShift{y}_mm' for k,x,y in s]);b.writerows(np.round(vals,4))
for j,key in enumerate(s):print(key,min((row[j+1],row[0])for row in vals),flush=True)
