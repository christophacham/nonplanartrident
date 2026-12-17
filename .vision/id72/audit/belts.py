from kin import *
import pickle
frame=pickle.load(open('../../../.working-dd15/hw/10.pkl','rb'));v,f=pickle.load(open('frame.pkl','rb'))
off=0;q=[]
for i,n,c,b,m in frame:
 if not(157<=i<=271 or 287<=i<=292 or 334<=i<=346)and b[5]>-300:
  if i in [361,362]:
   assert abs(v[off:off+len(m.vertices)]-m.vertices).max()<.001
   z=m.triangles
   print(i,[(u.tolist(),w.tolist())for u,w in zip(z.min(1),z.max(1)) if w[0]-u[0]>90][:8])
   q.append((off,off+len(m.vertices)))
  off+=len(m.vertices)
print(q)
ff=((f[:,0]>=q[0][0])&(f[:,0]<q[-1][1]))
ym=v[f,1].mean(1)
moved=ff & (ym>=170)&(ym<220)
pickle.dump((v,f[~moved]),open('stillFrame.pkl','wb'))
pickle.dump((v,f[moved]),open('beamBelt.pkl','wb'))
