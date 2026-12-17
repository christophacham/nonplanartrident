import os,sys
from pathlib import Path
dir=Path(__file__).resolve().parent
hw=dir.parents[1]
sys.path.insert(0,str(hw))
os.chdir(hw)
import graphics3
graphics3.dest=dir/'new'
graphics3.dest.mkdir(exist_ok=True)
src=(hw/'chassis3.py').read_text()
src=src.replace("for i,name,col,b,m in load('10'):", """# Order from the first anchored end around the machine and back to the other end.
tracks = {
  'A':[(188,190),(23,24),(38,39),(98,99),(101,),(86,87),(154,155),(227,)],
  'B':[(223,225),(90,91),(94,95),(34,35),(27,),(30,31),(123,124),(192,)]
}
lookup={idx:letter+str(k) for letter,row in tracks.items() for k,ids in enumerate(row) for idx in ids}
for i,name,col,b,m in load('10'):
 if i in (193,228,201,361,362,391,406,421):continue
 if i in (26,100):
  m,shaft=sorted(m.split(only_watertight=False),key=lambda a:-a.volume)
  add(shaft, 'A4' if i==100 else 'B4',silver,650)
 if i in lookup:
  gid=lookup[i]
  if gid[-1] in ('4','7'):
   add(m,gid,'d2d7de' if gid[-1]=='4' else 'adbcc9',5600)
  else:
   # Leave the inner race fixed to the bearing bolt. The annular outer ring rolls.
   radius=np.linalg.norm(m.vertices[:,:2]-(b[:2]+b[3:5])/2,axis=1)
   moving=np.all(radius[m.faces]>5.7,axis=1)
   add(m.submesh([moving],append=True,repair=False),gid,silver,710)
   add(m.submesh([~moving],append=True,repair=False),'beam' if gid[-1]=='0' else 'static',light,390)
  continue""")
src=src.replace("  if tag=='20':", "  if tag=='20':")
src=src.replace(" add(m,'static',cc,limit)",""" group='static'
 if '/X Axis/' in name:group='carriage' if '/MGN12H/' in name else 'beam'
 if i in (194,195,196,197,198,199,200,212):group='beamCover'
 if i in range(287,293) or i in range(334,347):group='beam'
 if i==485:group='static_crossbar'
 if i in (26,100):group='steppers'
 if i in (272,349,282,360):group='rails'
 add(m,group,cc,limit)""")
src=src.replace("export('trident',gr)", """# FYSETC parts from the installed 31 hardware datum. The CNC frame
# is a mesh reference, so do not discard it when reducing to CAD solids.
for file in sorted((root/'FYSETC StealthChanger/source/FYSETC_mesh_parts').glob('*.stl')):
 idx=int(file.name[:2])
 if idx in [7,8,11,12,25,26]: continue
 m=tm.load(file)
 m.apply_translation([-195+3.815,153.251+5.60,-204.809-3.161])
 cc='f15f37' if idx==5 else '394652' if idx in (0,1,23) else '117769' if idx==2 else 'ba9345' if idx in (14,28,29) else silver
 add(m,'carriage',cc,8500 if idx==5 else 1500 if idx==23 else 470)
os.chdir(dir);export('trident',gr)""")
src=src.replace(" if '16 R2 spool' in name:continue",""" if 669<=i<=674: continue
 if '16 R2 spool' in name:
  add(m,'static_spool',black if i in (675,676,686) else silver,5100);continue""")
src=src.replace("'40',","").replace("if i==0:continue","if i!=1:continue")
src=src.replace("os.chdir(dir);export('trident',gr)", """
def records(k):return pickle.load(open(dir/(k+'.pkl'),'rb'))
for i,n,c,b,m in records('pair'):
 add(m,'cooling',accent if c=='f00000' else main if 'duct' in n else black if 'GDSTIME' in n else silver,11000)
for i,n,c,b,m in records('skirt'):
 add(m,'static',main,22000)
for i,n,c,b,m in records('bay'):
 if i not in [0,1,2,3,5,6,8,9]:continue
 if i>=5:m.apply_translation([-.36,0,0])
 add(m,'static',black if i in (1,2,6,8) else '475363',2500)
os.chdir(dir);export('trident',gr)
""")
src=src.replace('if i not in (12,15,16,22):continue','if i not in (12,15,16,19,21,22,23,24):continue').replace('else black;limit=2700','else silver if i in (19,21,23,24) else black;limit=12500 if i==22 else 2700')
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
