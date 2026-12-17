from pathlib import Path
p=Path('make.py')
s=p.read_text()
s=s[:s.index("src=src.replace(\"export('trident'")]+'''src=src.replace("export('trident',gr)", """# FYSETC parts from the installed 31 hardware datum. The CNC frame
# is a mesh reference, so do not discard it when reducing to CAD solids.
for file in sorted((root/'FYSETC StealthChanger/source/FYSETC_mesh_parts').glob('*.stl')):
 idx=int(file.name[:2])
 if idx in [7,8,11,12,25,26]: continue
 m=tm.load(file)
 m.apply_translation([-195+3.815,153.251+5.60,-204.809-3.161])
 cc='f15f37' if idx==5 else '394652' if idx in (0,1,23) else '117769' if idx==2 else 'ba9345' if idx in (14,28,29) else silver
 add(m,'carriage',cc,8500 if idx==5 else 1500 if idx==23 else 470)
os.chdir(dir);export('trident',gr)""")
exec(src)
'''
s=s.replace(" if i in (193,228,361,362,391,406,421):continue", " if i in (193,228,201,361,362,391,406,421):continue")
s=s.replace(' if i in range(287,293)', ''' if i in (194,195,196,197,198,199,200,212):group='beamCover'
 if i in range(287,293)''')
Path('complete.py').write_text(s)
