from parms import *
import numpy as np,trimesh as tm,manifold3d as m,json,time
def solid(me):
 so=m.Manifold(m.Mesh(vert_properties=me.vertices.astype('float32').copy(order='C'),tri_verts=me.faces.astype('uint32').copy(order='C')))
 assert so.status()==m.Error.NoError
 return so
def strap(w=3.6,th=1.4,high=12,detail=32):
 # U passing under one wall, tangent to a circular bend on both sides
 def outline(t):
  r=3.55+t
  theta=np.linspace(0,np.pi/2,detail+1)
  right=[(1.85+r*np.sin(a),7.85-r*np.cos(a)) for a in theta]+[(1.85+r,high)]
  return [(-x,z) for x,z in right[::-1]]+right
 p=outline(th/2)+outline(-th/2)[::-1]
 from shapely import Polygon
 poly=Polygon(p)
 mesh=tm.creation.extrude_polygon(poly,w,engine='earcut')
 mesh.apply_translation([0,0,-w/2]);mesh.apply_transform(tm.transformations.rotation_matrix(np.pi/2,[1,0,0]))
 return mesh
if __name__=='__main__':
 M=[tm.load('results/'+n+'.stl') for n in names]; parts=[solid(a) for a in M]
 for i,(mesh,part) in enumerate(zip(M,parts)):
  print(names[i],mesh.is_volume,len(mesh.split(only_watertight=False)),part.volume(),flush=True)
  for j in range(i):assert (part^parts[j]).is_empty() or (part^parts[j]).volume()<.00001
 L=json.load(open('lattice.json'))
 counts=np.zeros(len(L['cells']),int)
 for w,h in [(4.0,1.8),(3.6,1.4)]:
  test=solid(strap(w,h))
  fail=[];st=time.time()
  for ix,(x,y,a,i,j) in enumerate(L['portals']):
   tie=test.rotate([0,0,a]).translate((x,y,0))
   # Intersect with the part closest to the path and any other bounding boxes overlapping it
   overlap=0.
   for part in parts:
    b=part.bounding_box()
    if x<b[0]-10 or x>b[3]+10 or y<b[1]-10 or y>b[4]+10:continue
    hit=part^tie
    if not hit.is_empty():overlap+=hit.volume()
   if overlap>0.00001:fail.append((ix,round(x,2),round(y,2),a,round(overlap,6)))
   if w==3.6 and overlap<.00001:counts[[i,j]]+=1
  print('strap',w,h,'mm. Total',len(L['portals']),'failed',len(fail),'time',time.time()-st,'failures',fail[:20],flush=True)
 print('access by cell',np.bincount(counts),flush=True)
