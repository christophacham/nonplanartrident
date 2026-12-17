from pathlib import Path
src=Path("prepareopen.py").read_text().replace('exec(s)','')
exec(src)
s=s.replace(' assert s.is_volume',''' assert s.is_volume
 s.vertices=s.vertices.astype(np.float32)
 s.merge_vertices()
 s.update_faces(s.nondegenerate_faces() & s.unique_faces())
 s.remove_unreferenced_vertices()
 print('cleaned',s.volume,len(s.faces),s.is_volume)
 assert s.is_volume''')
exec(s)
