from check import scene,wrap,dist,field,fcl
from leads import *
from build import lead,ds,bend
import time
raw=np.genfromtxt(ROOT/'Four-wall truss arms/Bed travel.csv',delimiter=',',skip_header=1)
M=np.load('frames.npz')
R,O,HH=(M[k] for k in ['R','O','hh'])
def limit(v,low,high):
 result=np.full(len(R),-1.e4)
 for j in range(4):
  q=v[:,(j+1)%4,:];p=v[:,j,:]
  result=np.maximum(result,np.where((p[:,1]>=low)&(p[:,1]<=high),p[:,2],-1e4))
  for y in (low,high):
   f=(y-p[:,1])/np.where(abs(q[:,1]-p[:,1])>1.e-9,q[:,1]-p[:,1],-1e-15)
   result=np.maximum(result,np.where((f>=0)&(f<=1),p[:,2]+f*(q[:,2]-p[:,2]),-1e4))
 return -170-result
P=np.array([[x,y,-294.3+DZ] for x,y in [(-322,20.8),(-68,20.8),(-68,282.8),(-322,282.8)]])
v=P@R.transpose(0,2,1)+O[:,None,:]
ceilbeam=limit(v,201,221)
def sets():
 d={};st=[];co=[]
 for n,c,vert,f in scene():
  if n=='plate':continue
  m=tm.Trimesh(vert,f,process=False)
  if n in ('fl','fr','rear'):d.setdefault(n,[]).append(m)
  elif n in ('head','beam') or n=='gantry' and vert[:,1].min()>160 and vert[:,1].max()<235:co.append(m)
  else:st.append(m)
 for j,g in enumerate(cq.importers.importStep(str(ROOT/'Inside bed cable cover/Source/22 Inside bed cable cover.step')).val().Solids()):
  (d['rear'] if j in [4,23,24] else st).append(mesh(g))
 return [tm.util.concatenate(d[k])for k in ('fl','fr','rear')],tm.util.concatenate(st),tm.util.concatenate(co)
def pose1(g,r,o):g.setTransform(fcl.Transform(np.ascontiguousarray(r),np.array(o)))
def screen():
 arms,stat,head=sets()
 A=list(map(wrap,arms));S=wrap(stat);H=wrap(head)
 kit=material()
 platebody=tm.util.concatenate([mesh(g)for _,g,_ in plate()[:10]])
 addon=tm.util.concatenate([mesh(g) for n,g,c in kit if 'stud' not in n])
 per=wrap(addon)
 ag=wrap(tm.util.concatenate([platebody,addon]))
 print('sweep',len(R),'beam plane at max',sum(ceilbeam<raw[:,3]),'min ceiling',min(ceilbeam),'first tilt',raw[ceilbeam<raw[:,3]][0][:2],flush=True)
 for i in [0,5371,10800]:
  print(i,raw[i,:2],ceilbeam[i],flush=True)
  for height in [0,raw[i,2],raw[i,3],min(ceilbeam[i],raw[i,3])-3]:
   pose1(ag,R[i],O[i]+[0,0,height]);print(height,dist(ag,S),dist(ag,H),flush=True)
 for n,g in enumerate([p(6471),p(6472)]):
  x=wrap(mesh(g));print('stock added to current',n,[dist(x,a)[0] for a in A],dist(x,S))
 rows=[]
 for i in range(len(R)):
  dg=[]
  for j,a in enumerate(A):
   pose1(per,R[i],O[i]-[0,0,HH[i,j]])
   dg.append(dist(per,a)[0])
  rows.append(dg)
  if i%1000==0:print(i, np.min(rows,0),time.strftime('%H:%M:%S'),flush=True)
 np.save('gaps.npy',rows)
 print('end',np.min(rows,0),np.argmin(rows,0),flush=True)
if __name__=='__main__':screen()
