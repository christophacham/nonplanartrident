from wingplates import *
def read(n):return c.Shape.importBrep(n+'.brep')
from screens import orientScreen
from spares import gasket
a=c.Assembly(name='R2 250 matched rear and concealed side mounts')
def add(s,name,kind=0):a.add(s,name=name,color=c.Color(*[(.18,.19,.20),(.92,.005,.01),(.08,.08,.09)][kind]))
add(read('endsRev'),'Rear grille')
for i,label in [(2,'Left'),(3,'Right')]:
 add(read('tidySide%d'%i),label+' grille')
 add(read('rev'+label[0]+'foot'),label+' rear corner')
 add(read('rev'+label[0]+'pad'),label+' rear accent',1)
 for j in range(3):add(read(f'clamp{i}{j}'),label+' clamp '+str(j+1))
 add(orientScreen(read('hexsheet1'),i),label+' side screen',2)
 add(orientScreen(read('hexsheet0'),i+2),label+' rear screen',2)
 add(gasket(i-2).translate((-.8,0,0)),'Right fan spacer '+str(i-1),2)
fn='upgrade/Rear and sides - installed.step'
a.export(fn)
q=c.importers.importStep(fn).val().Solids()
print(len(q),[i for i,k in enumerate(q) if not k.isValid()])
for i,k in enumerate(q):print(i,bb(k),k.isValid(),round(k.Volume(),1))
assert len(q)==19 and all(k.isValid() for k in q)
