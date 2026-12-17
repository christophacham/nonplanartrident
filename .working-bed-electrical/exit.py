from plan import *
from frame import plate as mech,rails
import cadquery as cq
hardware=mech()+list(rails())
p=plate[4][2]
source=Path('../outputs/R2 250/T-frame/Source/base.py').read_text()
exec('def curve('+source.split('def bends(')[1].split('def comp(')[0].replace('bends(p,r)','curve(p,r)').replace('rad=length/math.tan(t)','rad=[0,1.14,1.19][i] if i<=2 else length/math.tan(t);length=rad*math.tan(t)'))
body=tube(p,.6)
for n,g,c in hardware:
 a,b=base.bounds(body);f,d=base.bounds(g)
 if (a>=d-.0001).any()or(b<=f+.0001).any():continue
 if base.overlap(g,body)>1e-6: print(n,base.overlap(g,body))
q=np.vstack([np.array([e.positionAt(t).toTuple() for t in np.linspace(0,1,math.ceil(e.Length()/.1)+1)]) for e in curve(p,.6)])
print('new BS01 length on plate',sum(e.Length() for e in curve(p,.6)))
print('spacing',min((cKDTree(q).query(bendSamples(pt,r))[0].min()-.6-r,n)for n,r,pt in plate if n!=plate[4][0]))
new=list(csv.reader(open('old29B.csv')))
for t in new:
 if t[:2]==['Plate','BS01'] and int(t[2]) in (1,2):t[6]=str([0,1.14,1.19][int(t[2])])
with open('29B Bed paths.csv','w',newline='') as f:csv.writer(f).writerows(new)
