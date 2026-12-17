from math import pi
import geo as bed
from ties import *
from base import box
exec('def zipband('+Path('verify.py').read_text().split('def zipband(')[1].split('def aswire')[0])
readback()
s=Path('../.working-native/prepare.py').read_text()
exec('def controls'+s.split('def controls')[1].split('data={n:')[0])
nn=table(net);gg=table(geo)
for r in gg:
 if r[:2]==['Strap','HX442']:r[2]+=' MZ1 MZ2'
for j,k in enumerate(active):
 color=['#F4F3EA','#242227'][j]
 nn.append([k,'MZERO',['NC','COM'][j],'STOP6',['PG14','GND'][j],1.0,color])
 a=controls(R[k])
 print(k,'curve controls',len(a),min(x[3]for x in a[1:-1]))
 for i,p in enumerate(a):gg.append(['DC and sensors',k,'HX442',1.,color,i,*p,0,0])
gg.append(['Plug','PL18','MZ1 MZ2 STOP6 PG14 GND',0,'plug',0,-171.,244.92,-536.3,-162.6,249.99,-534.65])
assert len(nn)==88 and len(set((r[i],r[i+1])for r in nn[1:]for i in [1,3]))==174
export(net,nn);export(geo,gg)
a=list(bed.assembly())+added()
bed.export(a,'29M MultiHead Zero',Path('output/29M MultiHead Zero.step'))
for i,(n,g,c)in enumerate(a):
 print('%02d '%(i+1),n,bed.bounds(g).mean(0).round(2),flush=True)
