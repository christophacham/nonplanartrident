from inspectbase import *
a=near()
step=c.importers.importStep('../../outputs/R2 250/Front skirt proposal/Front corners - concept.step').val().translate((195,0,0))
for s in step.Solids():
 l=s.Center().x<0
 print('left' if l else 'right',s.isValid(),len(s.Shells()),s.Volume(),bb(s),a[14 if l else 9].Volume())
 for i in [11,12,16] if l else [6,7,16]:
  k=s.intersect(a[i])
  print(i,round(k.Volume(),4),bb(k) if k.Solids() else '')
