import numpy as np
import cartridge
from scipy.interpolate import CubicSpline
def test(a,n,c,path,r):
 start,end={
  'PT1000':((0,0,1),(0,0,1)),
  'Heater':((0,0,1),(0,0,1)),
  'Gauge service bend':((0,1,0),(1,0,0)),
  'Board output':((1,0,0),(0,0,1)),
  'Fan lead':((0,1,0),(0,0,1))}[n]
 x=np.r_[0,np.cumsum(np.linalg.norm(np.diff(path,axis=0),axis=1))]
 f=CubicSpline(x,path,bc_type=((1,start),(1,end)))
 t=np.linspace(0,x[-1],700); d=f(t,1);d2=f(t,2)
 R=np.linalg.norm(d,axis=1)**3/np.linalg.norm(np.cross(d,d2),axis=1)
 print(n, 'minR',round(min(R),3),'at',f(t)[R.argmin()].round(3),'len',round(np.linalg.norm(np.diff(f(t),axis=0),axis=1).sum(),2))
cartridge.tube=test
cartridge.loom()
