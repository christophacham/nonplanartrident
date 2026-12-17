from station import *
from env import *
rr={};gg={}
for idx,n,c,b,m in S.hw(10):
 if b[0]>-335 or b[4]<-12 or b[1]>82 or b[2]>-14 or b[5]<-155 or idx==480:continue
 if 157<=idx<=271 or 287<=idx<=292 or 334<=idx<=346:continue
 rr[str(idx)]=m.copy().apply_translation(-offset)
for idx,n,c,b,m in S.hw(10):
 if (157<=idx<=271 or 287<=idx<=292 or 334<=idx<=346) and b[0]<-335:gg[str(idx)]=m.copy().apply_translation(-offset).apply_translation([0,-122.451,0])
mount=S.cm(rr);beam=S.cm(gg)
def tmotion(i,t,h):
 if t=='fixed':return np.eye(4)
 if t=='crank':return rotate(shaftX,motorH[i],toRot(h)[i]-toRot(0)[i])
 if t=='rocker':return rotate(px,pz,angPin(px,pz,h))
 if t=='driver':return rotate(shaftX,motorH[i],phi(h)-phi(0))
 if t=='twin':return rotate(shaftX,motorH[i],deg(h)-deg(0))
 if t in ['slide','linear']:return T([0,0,h])
 z,p=(119.5,7.3) if i==0 else (94.8,5.8)
 return T([0,0,z])@np.diag([1,1,(p+h)/p,1])@T([0,0,-z])
def getmeshes(i):
 w=variant(i,0)
 g=[]
 for j,(t,n,s,c)in enumerate(w):
  if t=='spring':
   h=7.3 if i==0 else 5.8
   g.append((t,n,mesh(tube((pinX,pinY,119.5),Z,2.33,1.92,h)) if i==0 else mesh(tube((guideX,guideY[j-17],94.8),Z,2.8,2.4,h))))
  else:g.append((t,n,mesh(s)))
 return g
def inspect(i):
 print('\n',i,names[i],flush=True)
 v=getmeshes(i)
 rigid=S.cm({n:g for t,n,g in v if t=='fixed'})
 for j,(t,n,g)in enumerate(v):
  trials=np.linspace(0,13,53) if t!='fixed' else [0]
  ar=[];fb=[];body=[];envs=[]
  for h in trials:
   mat=tmotion(i,t,h)
   if t=='spring':g1=g.copy().apply_transform(mat);mat=np.eye(4)
   else:g1=g
   d,k=client.min_distance_single(g1,transform=mat,return_name=True)
   ar.append((round(d,3),k,round(float(h),2)))
   x,k=mount.min_distance_single(g1,transform=mat,return_name=True)
   fb.append((round(x,3),k,round(float(h),2)))
   if t!='fixed':
    # Narrow-phase hits on disjoint moving and fixed parts.
    hit,who,data=rigid.in_collision_single(g1,transform=mat,return_names=True,return_data=True)
    if hit:
     for k in who:
      pen=max(y.depth for y in data if k in y.names)
      if pen>.003:body.append((round(float(pen),3),k,round(float(h),2)))
  if min(ar)[0]<5 or min(fb)[0]<3 or body:
   print(n,min(ar),min(fb), 'self',max(body) if body else '',flush=True)
if __name__=='__main__':
 for i in [0,1,2,3]:inspect(i)
