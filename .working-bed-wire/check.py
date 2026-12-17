from build import *
import fcl
from vtk.util import numpy_support as ns
import vtk
import json,base64,gzip
def wrap(m):
 o=fcl.BVHModel();o.beginModel(len(m.faces),len(m.vertices));o.addSubModel(np.float64(m.vertices),np.int32(m.faces));o.endModel()
 return fcl.CollisionObject(o)
def dist(a,b):
 req=fcl.DistanceRequest(enable_nearest_points=True);res=fcl.DistanceResult()
 v=fcl.distance(a,b,req,res)
 return round(v,4),np.round(res.nearest_points[0],2)
def scene():
 html=(ROOT/'Four-wall truss arms'/'Bed travel.html').read_text()
 data=gzip.decompress(base64.b64decode(html.split('id=payload>')[1].split('</script>')[0]))
 for n,c,w,t in json.loads(data):
  v=np.frombuffer(base64.b64decode(w),dtype=np.int16).reshape(-1,3).astype('float32')/40
  f=np.frombuffer(base64.b64decode(t),dtype=np.uint32).reshape(-1,3)
  yield n,c,v,f
def objects():
 chassis=[];rear=[];plate=[]
 for n,c,v,t in scene():
  if n in ('fl','fr'):continue
  if n=='rear':rear.append(tm.Trimesh(v,t,process=False));continue
  if n=='plate':plate.append(tm.Trimesh(v,t,process=False));continue
  pt=v[t];k=(pt.max(1)>[-355,232,-600]).all(1)&(pt.min(1)<[-110,408,-173]).all(1)
  if not k.any():continue
  m=tm.Trimesh(v,t[k],process=False);m.remove_unreferenced_vertices()
  chassis.append(m)
 cover=cq.importers.importStep(str(ROOT/'Inside bed cable cover/Source/22 Inside bed cable cover.step')).val().Solids()
 print('kit',len(cover))
 for i,g in enumerate(cover):
  (rear if i in [4,23,24] else chassis).append(mesh(g))
 return tuple(tm.util.concatenate(k)for k in (chassis,rear,plate))
def field(m):
 pts=vtk.vtkPoints();pts.SetData(ns.numpy_to_vtk(np.ascontiguousarray(m.vertices,dtype='f'),deep=True))
 cells=vtk.vtkCellArray();cells.SetData(3,ns.numpy_to_vtkIdTypeArray(np.ascontiguousarray(m.faces.reshape(-1),dtype=np.int64),deep=True))
 g=vtk.vtkPolyData();g.SetPoints(pts);g.SetPolys(cells)
 b=vtk.vtkStaticCellLocator();b.SetDataSet(g);b.BuildLocator()
 pt=[0.,0.,0.];id=vtk.reference(0);sub=vtk.reference(0);d2=vtk.reference(0.0)
 def dist(p):
  b.FindClosestPoint(p,pt,id,sub,d2);return float(d2)**.5-4.25
 def fn(v):
  d=np.array([dist(p) for p in v]);i=np.argmin(d);return round(d[i],3),np.round(v[i],3)
 return fn
if __name__=='__main__':
 c,r,p=objects()
 cv=wrap(c);rv=wrap(r)
 items=cad()
 sm=[mesh(g) for _,g,_ in items]
 for j,a in enumerate(sm[22:],22):
  print(j,items[j][0],dist(wrap(a),cv if j<30 else rv))
  for i in range(22,j):
   d,p1=dist(wrap(a),wrap(sm[i]))
   if d<.01:print(' pair',i,j,d,p1)
 f1=field(c);f2=field(r);f3=field(tm.util.concatenate([p]+sm[:22]))
 pm=wrap(tm.util.concatenate(sm[:22]))
 for i in range(4):
  rr,off,h=reference(i)
  pm.setTransform(fcl.Transform(np.ascontiguousarray(rr),np.array(off)))
  rv.setTransform(fcl.Transform(np.eye(3),np.array([0.,0.,h])))
  v=lead(rr,off,h)
  t=np.r_[0,np.linalg.norm(np.diff(v,axis=0),axis=1).cumsum()]
  v=CubicSpline(t,v)(np.linspace(0,t[-1],2010))
  print('pose',i,dist(pm,cv),dist(pm,rv),'cable',f1(v),f2(v-[0,0,h]),f3((v[19:]-off)@rr))
