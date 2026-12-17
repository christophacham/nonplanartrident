from pathlib import Path
p=Path('proto.py');s=p.read_text().replace(" print('solid',",""" if not m.is_volume:
  m.update_faces(m.nondegenerate_faces());m.update_faces(m.unique_faces());m.remove_unreferenced_vertices()
  assert m.is_volume
  m.export(path);m=tm.load_mesh(path)
 print('solid',""")
p.write_text(s)
p=Path('slicing.py');s=p.read_text().replace('Crossbow C unified','Passive Crossbow prototype').replace('Trident - C - ','Passive Crossbow - ')
s=s[:s.index("if plate=='Graphite':jobs")]+"""if plate=='Fit':jobs=[(3,160,155)]
if plate=='Fine':jobs=[(0,113,165),(1,192,115),(2,204,189)]
if plate=='Graphite':jobs=[(0,113,165),(2,204,189)]
if plate=='Red':jobs=[(1,160,155)]
"""+s[s.index('t=[]'):]
s=s.replace("if plate in ('Turn','Fine','Graphite','Red'):","if i==0:").replace("'support_on_build_plate_only':'1'","'support_on_build_plate_only':'0'").replace("'support_threshold_angle':'40'","'support_threshold_angle':'42'")
s=s.replace(" edit(d)\n"," edit(d)\n for field in ['machine_start_gcode','machine_end_gcode']:d[field]=''.join(line for line in d[field].splitlines(keepends=True) if not line.strip().startswith('M1006'))\n")
p.write_text(s)
