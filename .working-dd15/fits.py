from common import *
x0=16.135
z0=19.445
def survey(i):
 m=mk(i);side=1 if i==37 else -1
 for y in [-27,-25.1,-24,-21,-20,-17.5,-17.18,-16,-15.74,-15.65]:
  a=np.radians(np.arange(0,360,15))
  dirs=np.c_[np.cos(a)*side,a*0,np.sin(a)]
  p=np.broadcast_to([x0*side,y,z0],dirs.shape)
  _,ids,loc=m.ray.intersects_id(p,dirs,return_locations=True,multiple_hits=False)
  arr=np.full(len(a),99.)
  arr[ids]=np.linalg.norm(loc-p[ids],axis=1)
  print(y, ' '.join('-' if x>5 else f'{x:.2f}' for x in arr))
if __name__=='__main__':
 survey(36);survey(37)
