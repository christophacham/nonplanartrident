from forces import grid,sav,LABELS,DIR
import numpy as np, csv
G=9.81
mat={'PETG 250':(250,1.27),'PETG 254':(254,1.27),'ASA 254':(254,1.07),'ABS 254':(254,1.04)}
cases={k:(w,w*w*200*rho/1e6,2.) for k,(w,rho) in mat.items()}
cases.update({'18 payload':(254,18.,2.),'36 payload':(254,36.,2.),'18 total':(254,16.,2.),'36 total':(254,34.,2.),'PETG 254 2x all':(254,2*cases['PETG 254'][1],4.)})
mags=np.array([list(map(float,r[3:])) for r in list(csv.reader(open('Magnet model.csv')))[1:] if r[0]=='80x10x3' and r[1]=='70' and r[2]=='2.9'])
FE=[np.loadtxt(f'FE{k}_2.0.csv',delimiter=',') for k in range(3)]
def params(s):
 return [np.stack([np.interp(s[...,k],fe[:,0],fe[:,i]) for k,fe in enumerate(FE)],axis=-1)/30 for i in [1,2,3]]
def pull(s):return np.interp(s,mags[:,0],mags[:,2])
def static(a,d,h,m,bed=2.):
 # Solve via vertical projection of combined centre of gravity onto ball plane
 ang=np.deg2rad(d);f=(bed*41.+m*(45.7+h/2))*np.tan(np.deg2rad(a))
 x=f*np.cos(ang);y=f*np.sin(ang)
 rear=(85*(bed+m)+y)/205.
 return G*np.stack([.5*(m+bed-rear-x/120),.5*(m+bed-rear+x/120),rear],axis=-1)
def statics():
 # Sample interval 0.25 deg, headings every 0.5 deg. Also analytic first zero of worst front.
 a,d=np.meshgrid(np.arange(0,30.01,.25),np.arange(0,360,.5),indexing='ij')
 R,B,S=grid(a.ravel(),d.ravel());s=S.reshape(a.shape+(3,));M=pull(s)
 stiff,stress,peak=params(s)
 levels=[];allcases=[];day=[]
 for name,(w,kg,bed) in cases.items():
  h=200.;n=static(a,d,h,kg,bed)
  for t in [0,5,10,15,20,22,23,24,25,26,27,28,29,30]:
   i=int(t*4);q=n[i];u=q*stiff[i];vm=q*stress[i];p=q*peak[i]
   for k in range(3):
    j=q[:,k].argmax();lo=q[:,k].argmin();jl=u[:,k].argmax()
    allcases.append([name,kg,bed,h,t,LABELS[k],q[lo,k],d[i,lo],(q[:,k]+M[i,:,k]).min(),q[j,k],d[i,j],s[i,j,k],u[jl,k],d[i,jl],vm[:,k].max(),p[:,k].max()])
  threshold=np.rad2deg(np.arctan(1/np.hypot(1/120,1/205)*(120/205)*(kg+bed)/(bed*41+kg*145.7)))
  at=np.nonzero((n+M).min((1,2))<=0)[0]
  print(name,'kg',kg,'level',n[0,0],n[0,0]*stiff[0,0],'30min,max,margin,vm,dz,unseat,mag',n[-1].min(),n[-1].max(),(n[-1]+M[-1]).min(),(n[-1]*stress[-1]).max(),(n[-1]*stiff[-1]).max(),threshold,a[at[0],0] if len(at) else 'none',flush=True)
  for h in range(201):
   m=kg*h/200; q=static(30.,d[-1],h,m,bed)
   levels.append([name,h,m,bed,(m+bed)*G,(bed*41+m*(45.7+h/2))/(bed+m),q.min(),(q+M[-1]).min(),q.max(),*(q*stiff[-1]).max(axis=0),q[:,2].max()*stress[-1,180,2],G*m*.5])
   if h in [0,50,100,150,175,200] and name in ['18 payload','36 payload','PETG 254']:
    day.extend([[name,h,head,*x,*y,*z,*v] for head,x,y,z,v in zip(d[-1],q,s[-1],q+M[-1],q*stiff[-1])])
  lost=next((r[1] for r in levels if r[0]==name and r[7]<=0),None)
  print('first height with lift at 30 deg',lost,flush=True)
 sav('Growth.csv','case height_mm payload_kg bed_kg weight_N cg_above_balls_mm min_reaction_N min_with_hot_pull_N max_reaction_N max_dz_FL_mm max_dz_FR_mm max_dz_rear_mm rear_p999_MPa shear_print_N'.split(),levels)
 sav('Support.csv','case payload_kg bed_kg height_mm tilt_deg mount min_N min_heading_deg min_hot_margin_N max_N max_heading_deg inward_at_max_mm max_dz_mm dz_heading_deg p999_MPa peak_MPa'.split(),allcases)
 sav('At30.csv',['case','height_mm','heading_deg']+[k+'_'+j for k in ['force_N','slide_mm','margin_N','linear_dz_mm'] for j in ['FL','FR','Rear']],day)
def dynamic(a,d,phase,w,kg,bed,h):
 # Periodic motion at fixed ball-plane reference. One cycle in 1 second, use exact time scaling.
 R,ball,s=grid(a,d);base=ball[:,0]+R@np.array([120.,85.,0.])
 vv=np.broadcast_to(np.array([0.,0.,1.]),ball.shape)
 tt=np.broadcast_to(np.c_[-DIR[:,1],DIR[:,0],np.zeros(3)],ball.shape)
 V=np.concatenate([vv,tt],axis=1)
 A=np.concatenate([V,np.cross(np.concatenate([ball,ball],axis=1),V)],axis=2).transpose(0,2,1)
 inertia=np.zeros((len(a),6));gravity=np.zeros_like(inertia)
 scale=len(phase)**2/1000
 def diff(p):return (np.roll(p,-1,axis=0)+np.roll(p,1,axis=0)-2*p)*scale
 for wid,th,z,mass in [(254.,8.6,41.,bed),(w,h,45.7+h/2,kg)]:
  for x,y,j in np.ndindex(2,2,2):
   xyz=[(2*x-1)*wid/np.sqrt(12),(2*y-1)*wid/np.sqrt(12),z+(2*j-1)*th/np.sqrt(12)]
   pos=base+R@np.array(xyz)
   for mat,f in [(inertia,diff(pos)),(gravity,np.broadcast_to([0.,0.,G],pos.shape))]:
    mat+=np.c_[f,np.cross(pos,f)]*(mass/8)
 L=np.linalg.solve(A,np.stack([gravity,inertia],axis=2))
 assert abs(L[:,:3,0]-static(a,d,h,kg,bed)).max()<1e-7
 assert abs(L[:,3:,0]).max()<1e-7
 speed=np.abs(np.roll(ball[:,:,2],-1,axis=0)-np.roll(ball[:,:,2],1,axis=0)).max()*len(phase)/2
 return L,s,speed,np.abs(diff(ball[:,:,2])).max()
def motion():
 rows=[]
 for case in ['18 payload','36 payload','PETG 254','18 total','36 total']:
  w,kg,bed=cases[case]
  for h in [50,100,150,175,200]:
   ph=np.linspace(0,2*np.pi,720,endpoint=False)
   for mode in ['orbit','rock']:
    headings=np.arange(0,360,5) if mode=='rock' else [0]
    a=15*(1-np.cos(ph)) if mode=='rock' else np.full_like(ph,30.)
    for direction in headings:
     d=np.full_like(ph,direction) if mode=='rock' else np.rad2deg(ph)
     L,s,speed,acc=dynamic(a,d,ph,w,kg*h/200,bed,h)
     M=pull(s);st=params(s)[0]
     for period in [24,8,4]:
      sol=L[...,0]+L[...,1]/period**2
      n=sol[:,:3];t=sol[:,3:]
      margin=n+M-abs(t)*np.sqrt(31.25)/5
      j,k=np.unravel_index(margin.argmin(),margin.shape);l,u=np.unravel_index(n.argmax(),n.shape)
      rows.append([case,h,mode,period,d[j],a[j],LABELS[k],margin.min(),n.min(),n.max(),LABELS[u],d[l],a[l],(n*st).max(),speed/period,acc/period**2,abs(t).max()])
 sav('Motion.csv','case height_mm path period_s worst_heading_deg worst_tilt_deg weakest_mount min_hot_margin_N min_vertical_N max_vertical_N max_mount max_heading_deg max_tilt_deg max_linear_dz_mm peak_Z_mm_s peak_Z_m_s2 peak_transverse_N'.split(),rows)
if __name__=='__main__':statics();motion()
