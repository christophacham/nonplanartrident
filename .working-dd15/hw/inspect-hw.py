import trimesh as t, numpy as np
a=t.load_scene('../../outputs/DownDraft20/DD20 - 15 installed heads.glb')
nodes=[a.graph[n][1] for n in a.graph.nodes_geometry if n.startswith('01 ')]
print("01",nodes)
print("unmatched:",[k for k in a.geometry if not k.startswith(('v20/','stock','guide','duct'))])
for k in ['v20/H_18','v20/baseH','stock1','stock55','../flush','duct33']:
 m=a.geometry[k]
 m.apply_scale(1000)
 m.merge_vertices(merge_tex=True,merge_norm=True);m.update_faces(m.nondegenerate_faces(height=1.e-7))
 m.remove_unreferenced_vertices()
 print(k,len(m.faces),'src',m.volume.round(2),m.extents.round(2))
 for i in (8,6,5,4,3):
  d=m.simplify_quadric_decimation(face_count=int(len(m.faces)*.165),aggression=i)
  print(i,len(d.faces),round(d.volume/m.volume,4),d.extents.round(1),d.is_watertight)
