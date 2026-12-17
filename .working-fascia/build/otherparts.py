from readbay import *
for j,o in enumerate(get(53).Solids()):
 if j in (248,235,251,229,231,233,238,239,241,242,243,246,249,250,255,258,261):
  o.exportBrep('rearhw%d.brep'%j)
  print(j,bb(o),flush=True)
