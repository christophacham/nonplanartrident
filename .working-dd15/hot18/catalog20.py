from assets20 import *
from trimesh.visual.material import PBRMaterial
import csv
import time
title='00 DD20 - Installed mount comparison'
series=[codes20[0:5],codes20[5:10],codes20[10:]]
data20={k:json.loads(Path('v20/stat'+k+'.json').read_text()) for k in codes20}
ac={k:data20[k]['cone'][0] for k in codes20}
style={0:'Low',6:'Middle',20:'High'}
def ix(k):return codes20.index(k)
def pos(k):return (100*((ix(k)%5)-2),0,181*(1-ix(k)//5))
def code(k):return '%02d'%(ix(k)+1)
def typename(k):return code(k)+' '+name20[k]+' - '+style[fps[k]]
def namepart(k,i):
 if i.startswith('v20/base'):return code(k)+' Mount - '+mount20[k]
 if i.startswith('v20/front'):return 'DD20 Waves - '+style[fps[k]]+' intake'
 if i in ids20[k]:
  n=ids20[k].index(i)
  return code(k)+' '+name20[k]+' - '+('sock' if i in soc.values() or col20(i)=='252f3b' else 'component %02d'%(n+1))
 if i.startswith('stock3') and '_' in i:return label(i.split('_')[0]).replace(' - low','')+' - '+style[fps[k]]
 return label(i)
@lru_cache(None)
def ring20(k):
 base='v20/Guide'+k
 if Path(base+'.brep').exists():return rd(base)
 angles[k]=ac[k];t=vert(k).Solids()
 for deg in [0,17,27,11,46,90]:
  obj=t[0].rotate((0,0,0),(0,0,1),deg).fuse(*t[1:],tol=1e-6)
  if obj.isValid() and len(obj.Solids())==1:break
 assert obj.isValid() and len(obj.Solids())==1
 p=obj.Solids()[0].translate((dX[k],0,dZ[k]));p.exportBrep(base+'.brep')
 return p
def check(k):
 print(k,'tip',dZ[k],'angle',ac[k],flush=True)
 assert abs(dZ[k]-data20[k]['tip_z'])<.008
def step20():
 rootA=cq.Assembly(name=title)
 for k in codes20:
  check(k)
  v=cq.Assembly(name=typename(k))
  for i in head(k):v.add(shape20(i),name=namepart(k,i),color=co(col20(i)))
  v.add(ring20(k),name='Guide - '+code(k)+' '+name20[k]+' %.2f deg'%ac[k],color=co('19aea2'))
  rootA.add(v,loc=cq.Location(cq.Vector(*pos(k))))
 print('export',flush=True)
 rootA.export(str(dest/(title+'.step')),write_pcurves=False)
 print('done',flush=True)
def glb20():
 scene=tm.Scene()
 r=tm.transformations.rotation_matrix(-np.pi/2,[1,0,0])@np.diag([.001,.001,.001,1])
 for k in codes20:
  x,y,z=pos(k);nm=typename(k);scene.graph.update(frame_to=nm,matrix=tm.transformations.translation_matrix([x*.001,z*.001,0]))
  for i in head(k)+['guide'+k]:
   guide=i.startswith('guide')
   n=nm+' / '+('Clearance %.2f deg'%ac[k] if guide else namepart(k,i))
   if i not in scene.geometry:
    m=mm(ring20(k)) if guide else mesh20(i).copy()
    m.apply_transform(r);c='19aea2' if guide else col20(i)
    m.visual=tm.visual.TextureVisuals(material=PBRMaterial(baseColorFactor=[int(c[j:j+2],16) for j in (0,2,4)]+[255],metallicFactor=.07,roughnessFactor=.63,doubleSided=True))
    scene.add_geometry(m,node_name=n,geom_name=i,parent_node_name=nm)
   else:scene.graph.update(frame_to=n,frame_from=nm,geometry=i)
 g=dest/'DD20 - 15 installed heads.glb';scene.export(g)
 q=tm.load_scene(g);print(q.bounds,len(q.geometry),len(q.graph.nodes_geometry),flush=True)
 assert len(q.graph.nodes_geometry)==sum(1+len(head(k)) for k in codes20)
if __name__=='__main__':
 if sys.argv[1]=='step':step20()
 elif sys.argv[1]=='glb':glb20()
