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
 if i in (193,228,361,362,391,406,421):continue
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
 if i in range(287,293) or i in range(334,347):group='beam'
 if i in (26,100):group='steppers'
 if i in (272,349,282,360):group='rails'
 add(m,group,cc,limit)""")
src=src.replace("export('trident',gr)","os.chdir(dir);export('trident',gr)")
exec(src)
