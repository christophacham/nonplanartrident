from geometry import *
from build import c
def shapeinfo(p):
 b=p.BoundingBox()
 return np.round([b.xmin,b.ymin,b.zmin,b.xmax,b.ymax,b.zmax],4)
def convert(g):return g.rotate((0,0,0),(1,0,0),-90).translate((195,-155.8,362.45))
m=cq.importers.importStep('v21.step').val().Solids()
q=source()
R,t,db=shift(0,0)
T=R@np.array([195.,155.8,-261.285])+t-[195.,155.8,-261.285]
P=cq.Assembly(name='NP motion')
keys=[0,0,0,0,0]
def put(g,num,label,color):
 keys[num]+=1
 name=['Plate','Left','Right','Rear','Frame'][num]+' '+str(keys[num])+' '+label
 P.add(g,name=name,color=c(color))
for i,f in enumerate(m):
 g=convert(f)
 if i<16:
  g=rotate3(g,R,T)
  put(g,0,names()[i], 'ball' if i in (10,12,14) else 'post' if i>9 else 'hot' if i in (4,9) else 'plate' if i in (0,2,5) else 'fix')
  print(i,shapeinfo(g),round(g.Volume()),np.round(g.Center().toTuple(),2))
 else:
  k,j=divmod(i-16,37)
  g=g.translate((0,0,db[k,2]))
  put(g,k+1, {0:'carriage',1:'rod A',2:'rod B',3:'clip A',4:'clip B',5:'N42',6:'tray'}.get(j,'hardware'),{0:'frame',1:'guide',2:'guide',3:'cap',4:'cap',5:'mag',6:'pocket'}.get(j,'fix' if j>26 or j%2 else 'insert'))
  a=shapeinfo(g); center=(a[:3]+a[3:])/2
  if j==0 or j==27:print(k,j,a,center)
  if a[2]>-6.01 and a[2]<2:print('mixed z',j,center)
for i in range(70,79):
 g=q[i].translate((-195.,-155.8,261.285+101.165))
 print(i,shapeinfo(g))
 put(g,4,names()[i], 'frame' if i in (70,73,74) else 'guide')
print(keys)
P.export('01 Bed motion.step',write_pcurves=False)
