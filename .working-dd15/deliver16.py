from d16 import *
import shutil
from pm import bad
m=tm.load('clean16.stl')
v=cq.Shape.importBrep('curve16.brep').Solids()[0]
def verify(m):
 print('check print',m.body_count,len(m.faces),m.is_volume,m.volume)
 assert m.is_volume and m.body_count==1 and bad(m)==0
verify(m)
p=m.vertices.copy();p[:,2]+=.64;r=np.hypot(*p[:,:2].T)-.75
print('cone',min(np.degrees(np.arctan2(p[:,2],r))),[min(p[:,2]-r*np.tan(np.radians(a))) for a in [20.15,26.63]])
m.vertices=m.vertices[:,[2,0,1]]
m.vertices-=m.bounds[0]
f=out/'DD16 - print face down.stl'
m.export(f)
verify(tm.load(f))
bolts=[cq.Shape.importBrep(f's{i}.brep') for i in [-1,1]]
for b in bolts:
 print('screw interference', v.intersect(b).Volume())
for s in [-1,1]:
 print('passage',s,v.intersect(cyl(axis*s,1.649,-32,-12)).Volume(),v.intersect(cyl(axis*s,2.75,-32,seat-.0001)).Volume())
def archive(solids,names,cols,doc,dest):
 assem(solids,dest,doc,(names,cols))
 p=cq.importers.importStep(str(dest)).val()
 print(doc,'reimport',len(p.Solids()),p.isValid(),[round(h.Volume(),3) for h in p.Solids()],flush=True)
 assert len(p.Solids())==len(solids) and p.isValid()
archive([v],['DD16 wave cover'],['dd6746'],'DD16 part',out/'DD16 - wave cover.step')
archive([v]+bolts,['DD16 wave cover','Left M3x40','Right M3x40'],['dd6746','a9b6c2','a9b6c2'],'DD16 mounting set',out/'DD16 - mounting set.step')
folder=out/'R2 250'
folder.mkdir(exist_ok=True)
archive([v.translate((-195.004,153.251,-204.809))],['DD16 wave cover'],['dd6746'],'DD16 part',folder/'32 DD16 wave cover.step')
shutil.copyfile(root/'outputs/DownDraft15/DD15 - lower screws.step',out/'Lower M3x40 pair.step')
