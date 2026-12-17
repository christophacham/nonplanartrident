import numpy as np, pickle, trimesh as tm,os
for tag,i in [('10',686),('41',22),('10',668)]:
 m=next(row[-1] for row in pickle.load(open('../../'+tag+'.pkl','rb')) if row[0]==i)
 for y in ([309,311,317,321,324.95] if i==686 else [400.1,402,403.1,404.5,406.5,408]):
  p=m.section([0,1,0],[0,y,0])
  if not p:continue
  for q in p.discrete:
   mid=(q.min(0)+q.max(0))/2
   if i==668 and mid[2]>-145 or abs(mid[0]-(75 if i==686 else -196.8))<2:print(i,len(q),mid.round(4),np.ptp(q,0).round(3))
a=tm.load_scene(os.environ['ROOT']+'/outputs/DownDraft20/DD20 - 15 installed heads.glb')
m=a.geometry['stock55'].copy().apply_scale(1000)
for y in [145.86,143,141,140,135]:
 print('INLET Y',y)
 for q in m.section([0,1,0],[0,y,0]).discrete:
  mid=(q.min(0)+q.max(0))/2
  if abs(mid[0])<7 and abs(mid[2])<10:print(len(q),mid.round(3),np.ptp(q,0).round(3))
