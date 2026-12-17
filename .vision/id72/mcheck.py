from arm import *
for k in 'CEFG':
 loc='r6/'+k
 before=pickle.load(open('../imx.pkl'if k!='G'else '../tune/G.pkl','rb'))
 start=36*'CEFG'.index(k) if k!='G'else 0
 before=before[start:start+36];after=pickle.load(open(loc+'.pkl','rb'))
 a=max(max(np.max(np.abs(u[1].min(0)-v[1].min(0))),np.max(np.abs(u[1].max(0)-v[1].max(0)))) for u,v in zip(before[7:],after[7:]))
 m=tm.load(loc+'.stl')
 print(k,'camera component bounds change',a,'flat area, height',round(m.area_faces[m.triangles[:,:,2].max(1)<.0005].sum(),2),m.extents[2])
 p,R,a,n,o,d,s,L,u,w,A,Bs,T=basis(k)
 angles=[];margin=[]
 for name,v,f,c in after[:7]:
  xyz=(v-p)@R
  front=xyz[:,2]<0
  if front.any():angles.append(np.degrees(np.arctan2(np.linalg.norm(xyz[front,:2],axis=1),-xyz[front,2])).min())
  margin.append(xyz[:,2].min())
 print(k,min(margin),angles)
