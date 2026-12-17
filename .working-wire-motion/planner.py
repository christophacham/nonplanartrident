from headscan import *
import ctypes as ct
a=np.load('sdf.npz');lo=a['pmin'];s=a['s'];d=a['d'];size=np.array(d.shape,np.int32);path=np.zeros(4096,np.int32)
func=ct.CDLL('./libsearch.so').astar
def point(x):return np.rint((np.array(x)-lo)/s).astype(np.int32)
def search(p0,p1,wall=.95):
 start=point(p0);goal=point(p1)
 for v in start,goal:
  if d[tuple(v)]<wall:
   offsets=np.indices([13]*3).reshape(3,-1).T-6
   dd=d[tuple((offsets+v).T)]
   valid=np.where(dd>=wall)[0]
   if not len(valid):print('buried',v*s+lo);return
   v[:]+=offsets[valid[np.argmin(np.linalg.norm(offsets[valid],axis=1))]]
 n=func(*[ct.c_void_p(t.ctypes.data)for t in [d,size,start,goal,path]],ct.c_float(wall))
 if not n:print('unreachable',p0,p1);return
 p=np.array(np.unravel_index(path[:n],d.shape)).T[::-1]*s+lo
 from shapely.geometry import LineString
 def rdp(q):
  if len(q)<4:return [q[0],q[-1]]
  err=np.linalg.norm(np.cross(q-q[0],q[-1]-q[0]),axis=1)/np.linalg.norm(q[-1]-q[0]);i=err.argmax()
  if err[i]<1.48:return [q[0],q[-1]]
  return rdp(q[:i+1])[:-1]+rdp(q[i:])
 print(np.array(rdp(p)).round(2))
if __name__=='__main__':
 search([11.8,10,26],[8,66,83.2],1.85)
 search([-12.8,-17.5,38],[-4,66,81],1.15)
 search([-9,43.8,72],[-21,66,90],1.25)
 search([-15,35,132],[-20,66,85],1.8)
