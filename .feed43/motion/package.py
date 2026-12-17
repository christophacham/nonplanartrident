from pathlib import Path
import numpy as np,csv,zipfile,shutil,os
base=Path(os.environ['R2'])
out=base/'V32 reach check'
out.mkdir(exist_ok=True)
def read(n):return np.loadtxt(n+'.csv',delimiter=',',skiprows=1)
def save(n,d,items):
 with (out/n).open('w')as f:
  f.write(','.join(items)+'\n')
  np.savetxt(f,d,fmt='%.5f',delimiter=',')
headers=open('raster3.csv').readline().strip().split(',')
s=read('raster3');u=read('upper3').reshape(9,101,-1)
chosen=np.vstack([s[s[:,1]<210],u[:,:51].reshape(-1,43)])
chosen=chosen[np.lexsort((chosen[:,0],chosen[:,1]))]
assert len(chosen)==2601 and len(np.unique(chosen[:,:2],axis=0))==len(chosen)
assert chosen[:,23:].min()>0 and abs(chosen[:,2:5]).max()<.01 and chosen[:,8:14].min()>0
assert np.all(np.isclose(np.mod(chosen[:,:2],5),0))
m=read('midfit');d=read('usable3')
xy=np.empty((len(m)+len(d),43));xy[::2]=d;xy[1::2]=m
assert np.max(np.linalg.norm(np.diff(xy[:,:2],axis=0),axis=1))<=2.50001
assert xy[:,23:].min()>0 and np.max(abs(xy[:,2:5]))<.01
def res(d):return np.column_stack([d,(d[:,0]<16)&(d[:,1]<25), (d[:,23:].min(1)<0) | (d[:,8:14].min(1)<0)])
h=headers+['In front left reserved zone','Modeled contact']
for name,a in [('Bed grid',chosen),('Perimeter and diagonals',xy),('All rows first fits',s),('Rear rows both directions',u.reshape(-1,43)),('Rear return 2.5 mm',read('return')),('Rear return 1.25 mm',read('finepass')),('Nominal full rectangle',read('all3'))]:
 save(name+'.csv',res(a),h)
 print(name,len(a),'contact',int(res(a)[:,-1].sum()),'reserve',int(res(a)[:,-2].sum()),'rmin',np.min(a[:,5:8],axis=0).round(2),'slide',np.ptp(a[:,17:23],axis=0).round(2),'max errors',abs(a[:,2:5]).max(0))
for k in ['Rear left.png','Reach.mp4']:shutil.copy2(k,out/k)
for k in [35,37,40,41,42,8,9,10,11,12,13,31]:
 j=np.argmin(xy[:,k]);print(headers[k],xy[j,:2],xy[j,k])
