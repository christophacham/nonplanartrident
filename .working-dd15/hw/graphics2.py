from pathlib import Path
from collections import defaultdict
import meshoptimizer as mo
import numpy as np, trimesh as tm, pickle, os, sys,subprocess, vtk
from vtk.util.numpy_support import numpy_to_vtk,numpy_to_vtkIdTypeArray,vtk_to_numpy
from trimesh.visual.material import PBRMaterial
from functools import lru_cache
root=Path(os.environ['ROOT'])
dest=Path('tmpweb')
dest.mkdir(exist_ok=True,parents=True)
def mesh(m,num):
 v=m.copy()
 v.merge_vertices(merge_tex=True,merge_norm=True)
 v.update_faces(v.nondegenerate_faces(height=1.e-7))
 v.remove_unreferenced_vertices()
 if len(v.faces)>num*1.1:
  src=np.ascontiguousarray(v.faces.ravel(),dtype=np.uint32)
  vv=np.ascontiguousarray(v.vertices,dtype=np.float32)
  out=np.empty_like(src)
  q=mo.simplify(out,src,vv,target_index_count=int(num)*3,target_error=.07,options=mo.SIMPLIFY_ERROR_ABSOLUTE)
  v=tm.Trimesh(vertices=vv,faces=out[:q].reshape((-1,3)),process=False)
  v.remove_unreferenced_vertices()
 return v
def normals(m):
 p=vtk.vtkPoints();p.SetData(numpy_to_vtk(np.ascontiguousarray(m.vertices),deep=True))
 c=vtk.vtkCellArray();c.SetData(3,numpy_to_vtkIdTypeArray(m.faces.ravel(),deep=True))
 g=vtk.vtkPolyData();g.SetPoints(p);g.SetPolys(c)
 n=vtk.vtkPolyDataNormals();n.SetInputData(g);n.SetFeatureAngle(33);n.SplittingOn();n.ConsistencyOff();n.ComputePointNormalsOn();n.ComputeCellNormalsOff();n.Update()
 data=n.GetOutput()
 return tm.Trimesh(vtk_to_numpy(data.GetPoints().GetData()).copy(),vtk_to_numpy(data.GetPolys().GetConnectivityArray()).reshape(-1,3).copy(),vertex_normals=vtk_to_numpy(data.GetPointData().GetNormals()).copy(),process=False)
def export(name,groups):
 s=tm.Scene()
 count=0
 for (grp,col),ms in groups.items():
  if not ms:continue
  m=normals(tm.util.concatenate(ms))
  m.visual=tm.visual.TextureVisuals(material=PBRMaterial(name=col,baseColorFactor=list(bytes.fromhex(col))+[255],metallicFactor=.44 if col in ('adbcc9','8194a3','dc9e50') else .1,roughnessFactor=.56,doubleSided=True))
  count+=len(m.faces)
  s.add_geometry(m,node_name=grp+'_'+col,geom_name=grp+'_'+col)
 s.export(name+'.glb')
 path=dest/(name+'.glb')
 subprocess.run(['tools/node_modules/.bin/gltfpack','-i',name+'.glb','-o',str(path),'-cc','-kn','-vp','16'],check=True)
 print(name,count,path.stat().st_size,flush=True)
def heads():
 a=tm.load_scene(root/'outputs/DownDraft20/DD20 - 15 installed heads.glb')
 shared=defaultdict(list)
 masks={0:defaultdict(list),6:defaultdict(list),20:defaultdict(list)}
 for k,v in a.geometry.items():
  separate=k in ['../flush','v20/front6','v20/front20','stock32','stock33'] or k.startswith(('stock32_','stock33_'))
  if separate or k.startswith('duct') or k.startswith('../') or k.startswith('stock') and k not in ['stock13','stock14','stock15','stock56']:
   col=bytes(v.visual.material.baseColorFactor[:3]).hex()
   col={'d5613b':'ff6438','3d4a5b':'334651','518885':'4ca59a','202835':'202d37','a7432e':'dc4f2f','9aa9b7':'adbcc9','737fa5':'52677a'}.get(col,col)
   grp='shell' if k.startswith(('duct','v20/front','../','stock32','stock33','stock40','stock34')) else 'body'
   if separate:q=masks[6 if k.endswith('6') else 20 if k.endswith('20') else 0]
   else:q=shared
   v.apply_scale(1000)
   q[grp,col].append(mesh(v,16000 if k=='stock55' else 12500 if k.startswith(('v20/front','../flush','duct')) else 5100 if k in ['stock34','stock40','stock10'] else 1500))
 export('downdraft',shared)
 for off,m in masks.items():export('front'+str(off),m)
 for i,code in enumerate('BDCEZAPVSHMRXGT'):
  gr=defaultdict(list)
  for n in a.graph.nodes_geometry:
   if not n.startswith('%02d '%(i+1)):continue
   _,k=a.graph[n]
   if not k.startswith(('v20/base','v20/'+code+'_','dh','ch','rh','bbody')) and k not in ('stock56','stock13','stock14','stock15','sD','sC','sR'):continue
   m=a.geometry[k].copy()
   m.apply_scale(1000)
   col=bytes(m.visual.material.baseColorFactor[:3]).hex()
   col='384e61' if 'base' in k else 'dc9e50' if col in ['d5a456','c39650'] else '303943' if col in ('252f3b','202835') else 'adbcc9' if col in ('8ca2b0','a7967c') else col
   gr['mount' if 'base' in k else 'hotend',col].append(mesh(m,min(17500,max(800,len(m.faces)*.13))))
  export('head%02d'%(i+1),gr)
if __name__=='__main__':heads()
