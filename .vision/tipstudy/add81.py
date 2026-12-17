from emit81 import *
a=cq.Assembly(name='DownDraft 81')
gs=cq.importers.importStep(str(dst/'32 DownDraft Bambu - wave cover.step')).solids().vals()
for i,g in enumerate(gs):add(a,['Cover','Top screw L','Top insert L','Top screw R','Top insert R'][i],g,'dc2d20' if i==0 else 'aabbc1' if i%2 else 'b79862')
for i,g in enumerate(cq.importers.importStep(str(dst.parent/'76 One-piece nozzle cover/76 EZON camera.step')).solids().vals()):add(a,'EZON '+str(i+1),g,'0d7088' if i==0 else 'ffdc4f' if i in range(5,16,2) else '30363a')
p=dst/'81 Installed with camera.step';a.export(str(p));chk(p,40)
