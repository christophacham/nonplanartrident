from twin import *
import trimesh as tm
s=cq.Shape.importBrep('twin.brep')
def exportmesh(s,file):
 print(file,bounds(s),flush=True)
 s.exportStl(file,tolerance=.01,angularTolerance=.09,relative=False)
 m=tm.load(file)
 m.merge_vertices(digits_vertex=5);m.update_faces(m.nondegenerate_faces()&m.unique_faces());m.remove_unreferenced_vertices();m.export(file);m=tm.load(file)
 print(m.extents,m.is_volume,m.is_watertight,m.body_count,m.volume,s.Volume(),len(m.faces),flush=True)
 assert m.is_volume and m.is_watertight and m.body_count==1 and abs(m.volume/s.Volume()-1)<.001
if __name__=='__main__':exportmesh(printed(s),'Twin 12032 - print twice.stl')
