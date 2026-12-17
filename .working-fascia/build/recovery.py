from join import *
import trimesh as tr
for name in ['Left front corner','Right front corner','Right foot accent']:
 m=tr.load(name+'.stl')
 print(name,len(m.faces),m.euler_number,m.is_winding_consistent)
 for q in sorted(m.split(only_watertight=False),key=lambda a:-len(a.faces))[:5]:
  print(len(q.faces),q.volume.round(2),q.is_watertight,q.bounds.round(2).flatten())
 for i in range(6,1,-1):
  t=m.copy()
  t.merge_vertices(digits_vertex=i)
  t.update_faces(t.nondegenerate_faces()&t.unique_faces());t.remove_unreferenced_vertices()
  print(i,t.is_watertight,len(t.edges_unique[tr.grouping.group_rows(t.edges_sorted,require_count=1)]) if False else t.euler_number,t.volume)
  if t.is_volume:break
