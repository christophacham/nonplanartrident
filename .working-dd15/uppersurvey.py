from common import *
a=cq.importers.importStep(str(next((root/'StealthChanger DownDraft').glob('V4*.step')))).val()
for i,p in enumerate(a.Solids()):
 b=box(p)
 if (b[5]>66 and b[4]<75) or (b[5]>16 and b[4]<22):
  print(i,np.round(b,3),round(p.Volume(),2), flush=True)
  p.exportBrep('default%d.brep'%i)
