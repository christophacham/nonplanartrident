from pick import pick
from match import get
from pathlib import Path
exec(Path('grid.py').read_text().split('for k in range(-1,121):')[0])
a=cq.importers.importStep('snap/PTFE snap guide - print 2.step').val().translate((0,0,-2.8))
v,f=a.tessellate(.05,.29)
part=tm.Trimesh([p.toTuple() for p in v],f)
def move(d,r,t):
 u=d-r;u=u-t*(t@u);u/=norm(u)
 return np.vstack([np.column_stack([np.cross(u,t),u,t,r]),[0,0,0,1]])
def verify(v,p,h,c,xy):
 gaps=[]
 for t,r,cp,s in zip(v['tang'],v['ring'],v['cp'],v['stations']):
  a=move(cp,r,t)
  sh=part.copy().apply_transform(a)
  hh=H.min_distance_single(sh,transform=tm.transformations.translation_matrix([*-xy,0]))
  fr=manager.min_distance_single(sh)
  top=-20-sh.bounds[1,2]
  q=(p-r)@a[:3,:3]
  dd=np.where(np.abs(q[:,2])<3.)[0]
  j=np.argmin(norm(q[dd]-[0,14.8,0],axis=1))
  ix=dd[j];sub=np.arange(max(0,ix-12),min(len(p),ix+13))
  sub=sub[np.abs(q[sub,2])<2.87]
  thro=2.46-norm(q[sub,:2]-[0,14.8],axis=1).max()-2/np.cos(np.radians(v['tilt'][len(gaps)]))
  # cable to projected clip, conservatively test short cylindrical regions
  u=(c-r)@a[:3,:3]
  su=np.column_stack([norm(u[:,:2],axis=1)-11.55,norm(u[:,:2]-[0,14.8],axis=1)-4.23])
  dist=np.hypot(np.maximum(0,su),np.maximum(abs(u[:,2])-2.8,0)[:,None]).min()-3
  gaps.append([thro,fr,hh,top,dist,seg(p)[ix]])
 return np.r_[np.min(gaps,0)[:5],np.array(gaps)[:,5]]
if __name__=='__main__':
 text=Path('grid.py').read_text()
 text='for k in range(-1,121):'+text.split('for k in range(-1,121):')[1]
 text=text.replace('a,n,q,st=choose(k)','a,n,stat,v=pick(k);q,st=v["q"],v["s"]').replace('xy,h,c=state(k)','xy,h,c=get(k)').replace(' rows.append([k,',' checks=verify(v,p,h,c,xy)\n if min(checks[:5])<.03:print("GUIDE",k,n,checks.round(2),flush=True)\n rows.append([k,').replace('seg(c)[-1]])','seg(c)[-1],*checks])').replace("'Loom moving length']","'Loom moving length','PTFE throat reserve','Guide to frame','Guide to head','Guide to lid','Guide to SHT cable envelope','Guide A tube station from bend','Guide B tube station from bend']").replace("'Travel.csv'","'snap/Travel.csv'").replace("'poses.npz'","'snap/poses.npz'")
 exec(text)
