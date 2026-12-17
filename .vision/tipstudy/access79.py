from check79 import *
from math import radians
kit=models()
# contract installation movement with the cover removed
def pose79(shift=0,tilt=0,lift=0):
 ctr=P+8.5*X+deck*U+depth*D
 rot=tm.transformations.rotation_matrix(-radians(tilt),D,ctr)
 rot[:3,3]+=X*shift+U*lift
 return rot
def motions():
 t=6.4
 for h in np.arange(18,0,-.15):yield 'lower',pose79(-3.6,t,h+.045)
 for x in np.linspace(-3.6,0,96):yield 'slide',pose79(x,t,.045)
 for u in np.linspace(t,0.01,50):yield 'seat',pose79(0,u,.045*u/t)
def checkmotion():
 cm=CollisionManager()
 for k,g in (kit|module|lead).items():
  if k.startswith(('Bridge','Compliant'))or 'BHCS'in k:continue
  cm.add_object(k,g)
 strip=kit['Bridge - 1 mm stainless']
 for which in ['lower','slide','seat']:
  data=[cm.min_distance_single(strip,transform=mat,return_name=True)for k,mat in motions() if which==k]
  print('strap',which,min(data),flush=True)
 driver=tm.creation.cylinder(radius=1.52,segment=[P-depth*0*D+depth*D+U*deck-X*span+U*h for h in [2.65,40]])
 print('driver',cm.min_distance_single(driver,return_name=True))
 print('with hotend',cmap(head('CPAP')).min_distance_single(driver,return_name=True))
 pad=b([0,deck-.325,2.54],[3.18,2.18,.65],.15,x=X,n=Y)
 for a in motions():
  if a[0]=='slide':
   d=cm.min_distance_single(mesh(optic(pad)),transform=a[1],return_name=True)
   if d[0]<=0:print('pad collision',d);break
 else:print('pad can slide')
if __name__=='__main__':checkmotion()
