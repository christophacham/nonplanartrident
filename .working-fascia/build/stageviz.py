from wingplates import *
from pathlib import Path
for n in [489,499,508,509,510,645,491,501]:
 o=c.Shape.importBrep('chassis%d.brep'%n)
 o.exportStl('Rch%d.stl'%n,tolerance=.03,angularTolerance=.14,relative=False)
for n in [235,248,251,231,250,258,261]:
 o=c.Shape.importBrep('rearhw%d.brep'%n)
 o.exportStl('Rplug%d.stl'%n,tolerance=.02,angularTolerance=.12,relative=False)
for n in [2,3]:
 for j in [0,1]:
  a=c.Shape.importBrep(('spacer'+str(j) if n==3 else 'fan'+str([6,8][j]))+'.brep')
  if n==3:a.translate((-.8,0,0)).exportStl('Rspace'+str(j)+'.stl',tolerance=.01,angularTolerance=.14,relative=False)
for n in ('chLfoot','chRfoot','chLpad','chRpad','endsRev','tidySide2','tidySide3','screena2','screena3','screena4','screena5'):
 a=tr.load(n+'.stl')
 print(n,a.is_volume,a.bounds.round(3),flush=True)
