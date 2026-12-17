from survey import *
a=cq.importers.importStep(str(root/'StealthChanger DownDraft/V4 StealthChanger DownDraft 4010.step')).val()
for i,g in enumerate(a.Solids()):
 g.exportBrep('stock%d.brep'%i)
 print(i,' '.join('%.2f'%x for x in box(g)),round(g.Volume(),1),g.isValid(),flush=True)
