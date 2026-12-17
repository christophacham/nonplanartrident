from revise import *
a=c.importers.importStep('14A Front corners.step').val().Solids()
t=a[0].translate((195,0,0))
for z in [-529,-527,-533,-535]:
 for k in [box(-171.16,-164.84,-3.16,3.16,z,-523),drill(-168,0,z,-523,3.16),drill(-168,0,z,-523,3.09)]:
  q=t.cut(k)
  print(z,q.isValid(),len(q.Solids()),q.Volume())
