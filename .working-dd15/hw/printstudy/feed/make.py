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
  add(m,'static',black if i in (675,676,686) else silver,5100);continue""")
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
exec(src)
gr=defaultdict(list)
def local(m,c,g):
 m.apply_translation([195, -153.251,204.809])
 m.vertices=np.stack([m.vertices[:,0],m.vertices[:,2],-m.vertices[:,1]],axis=1)
 gr[g,c].append(mesh(m,9800))
for i,n,c,b,m in records('cpap'):
 local(m,'353d48' if i<4 else c,'shell' if i<4 else 'board')
for i,n,c,b,m in records('line'):
 if i in (4,5):local(m,c,'shell')
 if i in (2,3,10,11):add(m,'fixed',c,2000)
export('cpap',gr)
