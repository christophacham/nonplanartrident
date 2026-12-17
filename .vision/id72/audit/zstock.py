from scales import *
import cadquery as cq
def solids(path):
 for m in cq.importers.importStep(path).solids().vals():
  v,f=m.tessellate(.075,.28);yield tm.Trimesh([p.toTuple() for p in v],f,process=False)
for j,m in enumerate(solids('../../../.work-bed-select/revised/20F Shared cable housing.step')):
 if j<10:print('20F',j,m.bounds.round(1).ravel())
 frame['20F '+str(j)]=m
for j,m in enumerate(solids('../../../.work-bed-select/revised/40B R2 clearance ducts.step')):
 frame['40B '+str(j)]=m
for j,m in enumerate(solids('../../../outputs/R2 250/Daylight B/80F Wired assembly.step')):
 frame['80F '+str(j)]=m
pickle.dump(frame,open('still','wb'))
