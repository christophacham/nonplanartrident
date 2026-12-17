from station import *
import shutil
store=folder/'pieces'
store.mkdir(exist_ok=True)
def ref(k):
 return cq.Shape.importBrep(str(store/(k+'.brep')))
def write(g,k):g.exportBrep(str(store/(k+'.brep')))
def collect():
 from env import S,delta
 for n in (49,50,44):
  g=S.read('31_'+str(n)).translate(tuple(delta))
  if n==44:
   g=g.intersect(box((43,3,78),(57.5,15.3,89))).Solids()
   g=max(g,key=lambda k:k.Volume())
  write(g,str(n))
 # Short section from the original integrated duct by the lever.
 g=S.read(S.root/'.working-integral/sideR').mirror('YZ').translate(tuple(delta))
 sec=g.intersect(box((20,23.5,76),(37.9,42,97.4))).Solids()
 print('section',[(round(a.Volume(),1),a.isValid(),bounds(a)) for a in sec])
 write(max(sec,key=lambda k:k.Volume()),'duct')
def post():
 # 20x20 section measured from the printer, 6 mm slots
 p=[(-9,-10),(-3,-10),(-3,-8),(-6,-8),(-6,-7.06),(-2.94,-4),(-.52,-4),(0,-3.7),(.52,-4),(2.94,-4),(6,-7.06),(6,-8),(3,-8),(3,-10),(9,-10)]
 pts=[]
 for j in range(4):
  for x,y in p:
   for _ in range(j):x,y=-y,x
   pts.append((x-10,y))
 g=xy(pts,59.5,105.31)
 return g.cut(cyl((-10,0,58),Z,2.1,109))
def fixture(i):
 # Integrated station ID on the nonproduction post offcut
 g=post()
 plate=box((-1.,-9.0,60.6),(1.25,9,76.8),1.8,'|X')
 tile=cq.Workplane('YZ',origin=(-.18,0,68.7)).text(codes[i],13.2,2,font='DejaVu Sans',kind='bold',combine=True).val()
 return g.fuse(plate).cut(tile).clean()
def refs(i):
 return [('fixed','2020 offcut '+codes[i],fixture(i),'506070'),('lever','Crossbow lever',ref('50'),'E53734'),('context','Crossbow pivot screw',ref('49'),steel),('context','Cutter seat section',ref('44'),gray),('context','CPAP lip section',ref('duct'),'53606B')]
if __name__=='__main__':
 collect()
 for t,k,g,c in refs(0):print(k,g.isValid(),len(g.Solids()),bounds(g))
