import numpy as np
setup={'C':([-421,308,-85],124,32,3.85),'E':([-355,-92,-193],34,12,3.75),'F':([-36,-85,-75],-34,32,3.5)}
setup["G"]=([25,353,-203.5],-132,3,4.35)
def axes(k):
 p,a,b,_=setup[k];a,b=np.radians([a,b])
 f=np.array([np.sin(a)*np.cos(b),np.cos(a)*np.cos(b),-np.sin(b)])
 r=np.array([np.cos(a),-np.sin(a),0])
 return np.array(p,float),np.stack([r,np.cross(r,f),-f],1)
if __name__=='__main__':
 for k in setup:
  p,R=axes(k)
  print(k, p+R@[0,-25,62],p+R@[0,-32,62],p+R@[0,-32,46],p+R@[0,-32,78])
