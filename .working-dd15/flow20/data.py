from footprint import *
import json,base64,csv
names=['Exact','Base','Port','Starboard','Low']
titles=['Flat · finer grid','Flat','Left side raised 12°','Right side raised 12°','Flat · reduced pressure']
def section(c,side,n):
 if side:
  x=np.linspace(-32,32,n);y=np.linspace(24.59,-7.35,round(n/2));X,Z=np.meshgrid(x,y)
  P=c.loc(X,0,Z);Y=X*0
  m=(Z<c.z[0]+np.clip(X*np.tan(c.ang),-6,6))
  U=c.uinterp(P)
  V=U[:,:,[0,2]]
 else:
  x=np.linspace(-18,18,n);y=np.linspace(12,-12,round(n*2/3));X,Y=np.meshgrid(x,y)
  X=X*np.cos(c.ang)
  Z=X*np.tan(c.ang)+c.z[0]+.55
  P=c.loc(X,Y,Z);m=X*0>1
  U=c.uinterp(P);V=U[:,:,[0,1]].copy()
  V[:,:,0]=np.cos(c.ang)*U[:,:,0]+np.sin(c.ang)*U[:,:,2]
 idx=tuple(np.clip(np.searchsorted(axis,v)-1,0,len(axis)-2) for axis,v in zip((c.x,c.y,c.z),P))
 solid=~c.fluid[idx]
 if side:
  # The upper half of the heat block is shown as an opaque silhouette in the cut.
  inside=solid&(abs(X)<12.)&(Z>1.6)
  solid=solid|(np.maximum.accumulate(inside,axis=1)&np.maximum.accumulate(inside[:,::-1],axis=1)[:,::-1])
  solid[:,:]&=~m
 else:
  solid=np.hypot(X,Y)<np.clip(.75+.75*(Z+.64)/1.35,.75,1.5)
 M=np.linalg.norm(U,axis=-1)
 V[m|solid]=0
 return x,y,M,V,solid,m
def pack(c,side,n):
 x,y,u,v,s,g=section(c,side,n)
 angle=np.rint((np.arctan2(-v[:,:,1],v[:,:,0])/np.pi+1)*126+1)
 angle[np.linalg.norm(v,axis=-1)<(.65 if side else .38)]=0
 q=np.clip(np.rint(u*22),0,250)
 q[s]=254;q[g]=255
 b=np.stack([q,angle],axis=-1).astype('u1').tobytes()
 return [len(x),len(y),base64.b64encode(b).decode()]
def emit():
 data=[]
 with open('Airflow.csv','w',newline='') as f:
  w=csv.writer(f)
  w.writerow(['Case','Total inlet pressure per blower (Pa)','Cells','Final iteration','L inlet (L/min)','R inlet (L/min)','Global flux imbalance (%)','Mean speed at ring (m/s)','Right','Rear right','Rear','Rear left','Left','Front left','Front','Front right','L pressure peak x (mm)','L pressure peak y (mm)','L peak (Pa)','R pressure peak x (mm)','R pressure peak y (mm)','R peak (Pa)'])
  for n,t in zip(names,titles):
   c=Case(n);c.report()
   L=list(hits(c));R=c.ring()
   w.writerow([t,30 if n=='Low' else 60,c.fluid.sum(),c.t,*np.round([*c.q,abs(c.error)*100,R.mean(),*R,*L[0],*L[1]],4)])
   data.append(dict(cut=pack(c,1,212),top=pack(c,0,180),a=round(float(c.tilt)),q=round(float(R.mean()),2),hits=np.round(L,2).tolist(),ring=np.round(R,2).tolist()))
 Path('maps.json').write_text(json.dumps(data,separators=(',',':'))+'\n')
if __name__=='__main__':emit()
