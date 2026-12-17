from wire import *
def rounded(a,step=.45):
 ps=np.array(a);v=ps[:,:3];q=[v[:1]]
 def line(x,y):
  n=int(np.linalg.norm(x-y)/step)+1
  q.append(np.linspace(x,y,n+1)[1:])
 for q0,q1,q2,r in zip(v,v[1:],v[2:],ps[1:,3]):
  u=q1-q0;t=q2-q1;lu=np.linalg.norm(u);lt=np.linalg.norm(t)
  if min(lu,lt)<.001:continue
  u/=lu;t/=lt
  ang=np.arccos(np.clip(t@u,-1,1));e=r*np.tan(ang/2)
  if ang<.001 or e<.001:line(q[-1][-1],q1);continue
  n=t-(u@t)*u;n/=np.linalg.norm(n)
  start=q1-e*u;line(q[-1][-1],start)
  angs=np.linspace(0,ang,int(ang*r/step)+2)[1:]
  q.append(start+r*(np.outer(np.sin(angs),u)+np.outer(1-np.cos(angs),n)))
 line(q[-1][-1],v[-1])
 return np.vstack(q)
def crossing(k,z=-501):
 p=rounded(R[k],.13)
 i=np.where((p[:-1,2]>z)&(p[1:,2]<=z))[0][0]
 end=p[i]+(p[i+1]-p[i])*(z-p[i,2])/(p[i+1,2]-p[i,2])
 return np.vstack([p[:i+1],end])
if __name__=='__main__':
 for k in cross:
  p=crossing(k,-500)
  print(k,'XY',p[-1,:2].round(2), 'L',np.linalg.norm(np.diff(p,axis=0),axis=1).sum().round(1),'XY offset',np.linalg.norm(p[-1,:2]-p[0,:2]).round(1))
 for k in R:
  if k.startswith(('HX','TD','TLF')):
   x,y,z=R[k][0][:3]
   if (x<-290 and y>170) or (x>-110 and y<165)or (y>300 and x>-190):print(k,x,y,z)
