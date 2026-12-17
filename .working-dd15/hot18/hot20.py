from design import *
from functools import lru_cache
dest=root/'outputs'/'DownDraft20'
dest.mkdir(exist_ok=True)
codes20="BDCEZAPVSHMRXGT"
name20=dict(zip(codes20,['Bambu','Dragon HF','Chube Compact','Revo Voron','TZ-V6 v2','Dragon ACE','Rapido HF','ReVolcano','Tricorn Short','HeatCore Air','Dragon ACE + MZE','Rapido UHF','Rapido X','Goliath Air','Tricorn Long']))
number=dict(zip(codes20,['B',24,29,25,30,21,27,26,32,'H',22,28,33,23,31]))
mount20=dict(zip(codes20,['DRGN + pilot relief','DRGN','CHBC','REVO','TZV6.2','D.ACE','RAPID','R.VOL','TRI.S','Blank + HC4','D.ACM','D.UHF','RAP X','GOLIATH','TRI.L']))
fps=dict(zip(codes20,[0]*5+[6]*5+[20]*5))
seat=dict(zip(codes20,[45.5,45.5,47.2,48.8,47.35,51,54,54.5,54,56.8,59,62.5,61.8,69.25,66]))
dZ={**{k:0. for k in codes20},'B':-.639799,'V':.1,'X':-.9}
dX={**{k:0. for k in codes20},'D':.035602,'B':.0002}
ids20={k:hot[k] for k in 'BDCR'}
src={}
cl20={}
def put(k,pre,ii,fn,primary=(),black=(),golden=(),copper=()):
 ids20[k]=[]
 for j in ii:
  i='v20/'+k+'_'+str(j)
  ids20[k].append(i)
  src[i]=(pre+str(j),fn)
  cl20[i]= ('8ca2b0' if j in primary else '252f3b' if j in black else 'd5a456' if j in golden else 'c68254' if j in copper else 'a1aeb8')
def sh(x,y,z,r=0,flip=False):
 def f(g):return tr(g.translate((-x,-y,-z)),r=r,flip=flip)
 return f
def ace(x,y,z,r):
 def f(g):return tr(g.translate((-x,-y,-z)).rotate((0,0,0),(0,1,0),90),r=r)
 return f
put('E','v20/L',[1],sh(369.57938,-155.172596,47.326008,180),[1])
put('Z','v20/L',[21,22,*range(24,33)],sh(409.581125,-155.2005,47.326008,180),[31],[29],[24],[32])
put('V','v20/L',range(50,58),sh(489.57938,-155.172596,47.226213,180),[50],[53],[57],[54])
put('A','v20/Ace',range(10),ace(13.873738,1.980448,20.864894,180),[3],[7],[9],[0])
put('M','v20/Ace',range(9),ace(21.873738,1.980448,20.864894,180),[3],[7],[],[0])
for j in [13,14]:
 i='v20/M_'+str(j);ids20['M'].append(i);src[i]=('v20/Ace'+str(j),ace(38.57,1.980448,20.864894,180));cl20[i]='d6a052' if j==14 else 'b99a65'
dZ['M']=-.4
# Volcano model provides both the loose extender and a sample V6 nozzle.
def mzext(g):
 return tr(g.translate((-36.719,-.451498,-3.507388)).rotate((0,0,0),(0,1,0),90),r=180,z=2.5)
put('P','v20/P',['s0','s1',0,6,10,11,13,14,20,21,23,24,26,27,28],sh(0,0,-12.5,-45),['s0'],[6],[23],['s1'])
put('S','v20/T',range(39,58),sh(27.042954,0.094205,7.014512,180),[57],[42],[54],[44])
put('H','heatcore/H',[j for j in range(20) if j not in (1,4,5,11,13)],sh(95.98594,8,-25.4,180),[18],[19],[6],[8])
put('X','v20/X',[1],sh(0,0,20.4,-90,True),[1])
put('G','v20/G',[0],sh(0,0,-25.75,90),[0])
put('T','v20/T',[0,1,4,5,9,10,11,14,15,16,18,19,20,22,24,31,33,36,38],sh(0,0,-5.,180),[24],[38],[5],[33])
def mounted(k):return 'v20/base'+str(number[k])
def prepare(k):
 for i in ids20[k]:
  if i not in src:continue
  n,fun=src[i]
  g=fun(rd(n))
  g.exportBrep(i+'.brep')
  g.exportStl(i+'.stl',tolerance=.009,angularTolerance=.125,relative=False)
  print(i,box(g).round(3),g.isValid(),flush=True)
if __name__=='__main__':
 for k in sys.argv[1]:prepare(k)
