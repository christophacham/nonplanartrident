from join import *
import trimesh as tr
out=Path('../../outputs/R2 250/Curved front')
out.mkdir(exist_ok=True)
v=loadb('main')
# Add small support for the transition at the last half cell, under the grille
# The original foot bodies have separate red pads.
m= c.importers.importStep('14A Front corners.step').val().Solids()
src=c.Assembly(name='R2 curved front')
src.add(v.translate((-195,0,0)),name='Curved grille and USB carrier',color=c.Color(.14,.14,.14))
for k,s in enumerate(m):
 n=['B left main','B left accent','A right main','A right accent'][k]
 src.add(s,name=n,color=c.Color(*([.14,.14,.14] if not k%2 else [.90,.02,.02])))
src.export(str(out/'51B Curved front and feet.step'))
a=c.importers.importStep(str(out/'51B Curved front and feet.step')).val()
print('source',a.isValid(),len(a.Solids()),[round(q.Volume()) for q in a.Solids()])
for n in ['full','main','accent']:
 o=loadb(n)
 o.exportStl('fine'+n+'.stl',tolerance=.012,angularTolerance=.09,relative=False)
 g=tr.load('fine'+n+'.stl')
 print(n,len(g.faces),g.is_volume,g.volume)
