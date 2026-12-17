from arm import *
import base64 as b64,json,os
dest=Path('../../outputs/R2 250/Industrial camera mounts')
for d in [dest,dest/'Print',dest/'CAD',dest/'Source']:d.mkdir(exist_ok=True)
def enc(a,dtype):return b64.b64encode(np.array(a,dtype).tobytes()).decode()
def serialize():
 data={}
 for k in 'CEFG':
  p,R,a,n,o,d,s,L,u,w,A,Bs,T=basis(k)
  arm=pickle.load(open('r7/'+k+'.pkl','rb'))
  arm.append(pickle.load(open('r7/'+k+'rail.pkl','rb')))
  rows=[]
  M=np.stack([d,Z,s],0)
  if np.linalg.det(M)<0:M[0]*=-1
  center=np.round((arm[0][1].max(0)+arm[0][1].min(0))*.5,4)
  for j,(name,v,f,c) in enumerate(arm):
   shift=(u*43 if j>=7 and j<36 else (n*48 if j in [1,3] else n*0 if j in [36,2,4] else -u*32+n*25 if j==6 else -u*13+n*25 if j==5 else np.zeros(3)))
   if j<36 and j not in [2,4]:shift+=n*25 if j!=5 and j!=6 else np.zeros(3)
   # Tessellation splits normals at hard edges
   assert np.max(f)<65536
   rows.append([name,enc(v-center,'<f4'),enc(f,'<u2'),c,shift.round(5).tolist()])
  v=arm[0][1];q=(v-center)@M.T
  data[k]=dict(rows=rows,mat=M.round(7).ravel().tolist(),offset=((-q.max(0)-q.min(0))*.5).tolist(),s=s.tolist(),d=d.tolist(),height=round(np.ptp(q[:,2]),2),dims=np.ptp(q,0).round(1).tolist(),holes=[-20-i for i in dims[k][:2]],fl=setup[k][-1],normal=n.tolist())
 Path('asm.json').write_text(json.dumps(data,separators=(',',':')))
if __name__=='__main__':serialize()
