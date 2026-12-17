from revise import *
feet=[o.translate((195,0,0)) for o in c.importers.importStep('14A Front corners.step').val().Solids()]
for n,t in [(1,feet[2]),(-1,feet[0]),(1,loadb('../flush/foot9')),(-1,loadb('../flush/foot14'))]:
 for z in [-523.15,-522.96,-523]:
  b=drill(168*n,0,-536,z,3.16)
  o=t.cut(b)
  print(n,z,t.isValid(),o.isValid(),len(o.Solids()),round(o.Volume(),3),flush=True)
