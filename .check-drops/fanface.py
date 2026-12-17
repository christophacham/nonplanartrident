from geom import *
for k in ['fan1','fan0','fan7','fan6']:
 a=get(k)
 print(k)
 for y in ([246,245.4,249,252,254] if k in ['fan1','fan0'] else [116,116.6,113,110,108]):
  sect=a.section([0,1,0],[0,y,0])
  if not sect:continue
  for d in sect.discrete:
   if d[:,2].min()<-399:
    print(y,np.r_[d.min(0)[[0,2]],d.max(0)[[0,2]]].round(1).tolist())
