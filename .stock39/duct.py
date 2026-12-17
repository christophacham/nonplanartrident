from workspace import *
for nm in ['sideR','crown']:
 o=S.read(S.root/'.working-integral'/nm)
 if nm=='sideR':o=o.mirror('YZ')
 g=o.translate(tuple(delta))
 s=g.intersect(box((18,22,77.0),(39,48,113))).Solids()
 print(nm,bounds(g),[(b.isValid(),round(b.Volume(),2),bounds(b))for b in s],flush=True)
 max(s,key=lambda z:z.Volume()).exportBrep(str(here/(nm+'.brep')))
