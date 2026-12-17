import trimesh as tr,numpy as np,sys
import manifold3d as m
import os
def loadm(n):
 t=tr.load(n+'.stl')
 return m.Manifold(m.Mesh(np.array(t.vertices,dtype='float32'),np.array(t.faces,dtype='uint32')))
def mesh(b):
 v=b.to_mesh();return tr.Trimesh(v.vert_properties[:,:3],v.tri_verts)
def make(q):
 v,f=q.tessellate(.01,.09)
 o=tr.Trimesh(np.array([p.toTuple() for p in v]),np.array(f))
 o.update_faces(o.nondegenerate_faces() & o.unique_faces())
 o.remove_unreferenced_vertices()
 a=m.Manifold(m.Mesh(np.array(o.vertices,dtype='float32'),np.array(o.faces,dtype='uint32')))
 if not a.volume()>0:print('invalid tool',q.Volume(),o.is_volume)
 return a
if __name__=='__main__':
 s=open('buildback.py').read()
 s=s[:s.index(" b=status('top'")]+""" a=loadm('openlive')
 for v in adds:a=a+make(v)
 for v in cuts:a=a-make(v)
 print(a.status(),a.volume())
 mesh(a).export(sys.argv[1]+'.stl')
optimize(None)
"""
 exec(s)
