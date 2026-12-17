from review import *
from scipy.optimize import minimize_scalar
from pathlib import Path
import os
out=Path(os.environ['R2'])/'Rear left flat bed'
obs=pickle.load(open('obs.pkl','rb'))
frame=Tree({k:v for k,v in obs[2].items() if k!='41-22'})
a=pickle.load(open('corner/bed.pkl','rb'));pieces={n:(v+[0,0,65],f)for n,(v,f),c in a[:60]}
import cadquery as cq
pieces['bed sleeve']=mesh(cq.Shape.importBrep('corner/bedlead.brep'))
bed=Tree(pieces)
for i in [0,2,3]:
 d=np.load('corner/sweep%d.npz'%i);rows=np.loadtxt('corner/sweep%d.csv'%i,delimiter=',',skiprows=1)
 rec=[]
 for j,(uv,v0)in enumerate(zip(d['xy'],d['x'])):
  S=poles(v0,uv)
  w=BSpline(np.arange(-3,n+4),S[2],3)
  pp=M@S
  p=pp[2];g,key,k=frame.gap(p,2.,12)
  fun=lambda t: frame.gap(w(t).reshape(1,3),2.,12)[0]
  r=minimize_scalar(fun,bounds=(max(0,(k-2)/30),min(24,(k+2)/30)),method='bounded')
  close=min(g,r.fun)
  gap=min(bed.gap(h,rd,180)[0]for h,rd in zip(pp,[9.5,3.,2.]))
  rec.append([*rows[j,:31],close,*rows[j,32:],gap])
 rec=np.array(rec)
 print(i,'minimum',rec[:-2,31].min(),rec[np.argmin(rec[:-2,31]),:2], 'bed',rec[:-2,-1].min(), 'last',rec[-3:,31], flush=True)
 np.savetxt('corner/fine%d.csv'%i,rec,delimiter=',',fmt='%.5f',header=','.join(headers+['Free runs to level plate and T frame']),comments='')
 v=rec[:-2]
 np.savetxt(out/{0:'Front approach.csv',2:'Right approach.csv',3:'Right approach repeat.csv'}[i],v,delimiter=',',fmt='%.5f',header=','.join(headers+['Free runs to level plate and T frame']),comments='')
