from design import *
from trimesh.visual.material import PBRMaterial
scene=tm.Scene()
r=tm.transformations.rotation_matrix(-np.pi/2,[1,0,0])@np.diag([.001,.001,.001,1])
def addmesh(i,name,x=0,z=0):
 c=display(i);m=view(i).copy();m.apply_transform(r)
 m.visual=tm.visual.TextureVisuals(material=PBRMaterial(baseColorFactor=[int(c[j:j+2],16) for j in (0,2,4)]+[255],metallicFactor=.08,roughnessFactor=.64,doubleSided=True))
 T=tm.transformations.translation_matrix([x*.001,z*.001,0]);n=name+' - '+label(i)
 if i not in scene.geometry:scene.add_geometry(m,node_name=n,geom_name=i,transform=T)
 else:scene.graph.update(frame_to=n,geometry=i,matrix=T)
for k in codes:
 for i in group(k):addmesh(i,names[k],X[k])
 for i in hot[k]:addmesh(i,names[k]+' alignment',X[k]-xref[k],tier-zref[k])
 addmesh('cone'+k,names[k]+' envelope',X[k],tier)
g=out/'DD18 - Side by side.glb'
scene.export(g)
q=tm.load_scene(g);print(q.bounds,len(q.geometry),len(q.graph.nodes_geometry));print(scene.bounds,len(scene.geometry),len(scene.graph.nodes_geometry))
