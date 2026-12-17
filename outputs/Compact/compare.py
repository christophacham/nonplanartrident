import numpy as np, csv
import os
from pathlib import Path
def high(x,w,p=.999):
 idx=x.argsort()
 return x[idx[np.searchsorted(np.cumsum(w[idx]),w.sum()*p)]]
def metrics(f):
 m=np.load(f)
 t=m['t'].T;X=m['p'].T[t];V=np.abs(np.linalg.det(X[:,1:]-X[:,:1]))/6
 vm=m['vm']; x,y,z=m['C']
 u=m['disp'].T[t]; grad=np.linalg.solve(X[:,1:]-X[:,:1],u[:,1:]-u[:,:1]);eps=(grad+grad.transpose(0,2,1))/2
 stress=(1800/1.35)*(eps+.35/.30*np.trace(eps,axis1=1,axis2=2)[:,None,None]*np.eye(3))
 st=np.linalg.eigvalsh(stress)[:,-1]; W=np.einsum('ijk,ijk->i',stress,eps)*.5*V
 assert np.max(abs(vm-np.sqrt(1.5*(stress**2).sum((1,2))-.5*np.trace(stress,axis1=1,axis2=2)**2)))<.01
 print(f)
 for name,k in [('nut end',x<=-48),('elbow',(x>-48)&(x<-20)),('slide',x>=-20)]:
  orig='FullTilt' in str(f)
  load=301.749 if orig or 'C2_' in str(f) else 254.7785
  print(name, 'energy %',round(100*W[k].sum()/W.sum(),2),'stress99.9 at 36',round(high(vm[k],V[k])*load/30,1),'worst tension loc',m['C'][:,np.argmax(np.where(k,st,-1e10))].round(1))
 return W.sum()*2/30
if __name__=='__main__':
 metrics('../FullTilt/rear30.npz')
 data=[]
 for k,part in enumerate(['Left','Right','Rear']):
  pos=27.465 if k==2 else 27.955
  f='C'+str(k)+'_2.0'
  disp=metrics(f+'.npz')
  cur=np.loadtxt('../FullTilt/FE'+str(k)+'_2.0.csv',delimiter=',')
  test=np.loadtxt(f+'.csv',delimiter=',')
  assert abs(test[-1,1]-disp)<1.e-4
  for load in [18,36]:
   n=([156.075,301.749] if k==2 else [131.3816,254.7785])[int(load==36)]
   for ver,t in [('Current',cur),('Compact',test)]:
    d,s,peak=[np.interp(pos,t[:,0],t[:,j])*n/30 for j in [1,2,3]]
    print(part,load,ver,'force',n,'dz',d,'vm',s,'peak',peak,'al',d*1.8/69)
    data.append([part,load,ver,n,pos,round(d,3),round(s,2),round(peak,2),round(d*1.8/69,3)])
 with open('Comparison.csv','w') as fp:
  w=csv.writer(fp);w.writerow('Carriage Payload_kg Design Peak_vertical_N Slide_mm Displacement_ASA_mm von_Mises_p999_MPa Local_peak_MPa Ideal_metal_scaling_mm'.split());w.writerows(data)
