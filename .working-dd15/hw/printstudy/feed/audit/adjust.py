from pathlib import Path
p=Path('normal.py')
src=p.read_text().split('\nexec(src)')[0]
changes="""
# The curved fascia replaces front corner plastics only. Preserve
# their four hardware kits, including the two front rubber feet.
src=src.replace(" if '14 R2 feet' in name and b[4]<45 and b[2]<-510:continue","")
src=src.replace(" if '14 R2 feet' in name and b[2]<-588:cc=accent","")
src=src.replace(' if size<10 and', ''' if '14 R2 feet' in name:
  if i in [445,446,455,456]:continue
  if 'Rubber Foot:' in name:
   station=('F' if b[1]<100 else 'R')+('L' if b[0]<-195 else 'R')
   add(m,'static_foot_'+station,'404040',1200)
  elif 'skirt_corner' in name:add(m,'static',accent if col=='f00000' else main,4300)
  else:add(m,'static',gold if 'Heat Set' in name else silver,340)
  continue
 if 619<=i<=668 and 'SHCS' in name:
  add(m,'static',silver,265);continue
 if size<10 and''')
src=src.replace('   if i not in [12,14,47]:continue', '''   if i not in [12,14,47]:
    if i in (20,21,22,24,27,28,29,31,34,36,37,38,39,40,42):
     add(m,'static',green if i==24 else light if i in (22,37,38) else black,1200)
    continue''')
src=src.replace(" if i not in [0,1,2,3,5,6,8,9]:continue",''' if i not in [0,1,2,3,5,6,8,9]:
  if i>=234:
   if i in (234,236,244,245,247,256,257,259,260):m.apply_translation([-.36,0,0])
   gp='static_inlet' if i in (235,248,251) else 'static'
   cc='393c42' if i==248 else '45474b' if i==251 else '1a2024' if i==235 else silver
   add(m,gp,cc,4100 if i in (248,251) else 325)
  continue''')
src=src.replace("os.chdir(dir);export('trident',gr)",'''add(tm.load(root/'outputs/R2 250/55 IEC body.stl'),'static_inlet','202227',3200)
os.chdir(dir);export('trident',gr)''')
exec(src)
"""
Path('repack.py').write_text(src+changes)
