from fit import *
import csv
A=cq.Assembly(name='Rear compact - fit concept')
cad=hw()[2]
# All solids in rear slide coordinates. Include rod bridges and their corresponding 4 screws and inserts.
n=model(2)
def put(g,name,col):
 A.add(g,name=name,color=cq.Color(*col))
put(n,'Rear compact prototype',(.21,.38,.53))
for i,label in [(1,'Guide left'),(2,'Guide right'),(3,'Outer bridge'),(4,'Inner bridge'),(5,'80 x 10 x 3 magnet')]:
 put(cad[i],label,[(.72,.77,.8),(.72,.77,.8),(.31,.71,.67),(.31,.71,.67),(.96,.62,.19)][i-1])
for i in range(7,15):put(cad[i],('Screw ' if i%2 else 'Insert ')+str(i),(.54,.57,.61) if i%2 else (.82,.55,.2))
for g,label in [(spacer(),'End spacer'),(cq.Solid.makeCylinder(1.5,30,(79,-15,-10.35),(0,1,0)),'Pin envelope - no locking feature')]:
 for o in [n,cad[5],cad[1],cad[2]]:
  print(label,round(g.distance(o),4),g.intersect(o).Volume())
  assert g.intersect(o).Volume()<1e-4
 put(g,label,(.88,.34,.07))
A.export('Rear compact - slide concept.step',write_pcurves=False)
for k in range(3):
 a=model(k)
 print(LABELS[k],a.isValid(),a.Volume(),old(k).Volume(),bbox(a))
 assert a.isValid()
print(len(cq.importers.importStep('Rear compact - slide concept.step').val().Solids()))
