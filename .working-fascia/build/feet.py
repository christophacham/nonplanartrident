from join import *
import trimesh as tr
src=c.importers.importStep('../../outputs/R2 250/Front skirt proposal/Front corners - concept.step').val().Solids()
orig=[o.translate((195,0,0)) for o in loadb('../nearr2').Solids()]
feet=c.Assembly(name='R2 front pair')
for q in src:
 l=q.Center().x<-195
 label='Left' if l else 'Right'
 for name,o,rgb in [(label+' front corner',q,(.14,.14,.14)),(label+' foot accent',orig[15 if l else 10].translate((-195,0,0)),(.9,.02,.02))]:
  print(name,o.isValid(),len(o.Solids()))
  feet.add(o,name=name,color=c.Color(*rgb))
  o.exportStl(name+'.stl',tolerance=.02,angularTolerance=.105)
  m=tr.load(name+'.stl')
  print(m.is_volume,m.volume,o.Volume(),len(m.split(only_watertight=False)))
feet.export('14A Front corners.step')
