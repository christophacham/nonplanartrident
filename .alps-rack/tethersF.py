from latestF import *
from scipy.spatial import cKDTree
# Rigid shift applies only to short sleeve. Rest of hose needs separate dynamic checks.
minima=[]
for tag,mesh,offset in [('Raised at Y153.251','live',153.251),('Handoff Y64','handoff',64),('Raised at Y168','working',168)]:
 lines=shift(stored(mesh),[0,-offset,0])
 tubes=bvh(combine(lines))
 for n,z in [('Receiver',h),('Released receiver',hopen),('Hose sleeve',cuff)]:
  minima.append([tag,n,dist(bvh(combine(z)),tubes,[0,0,0])])
print('Tethers',minima)
table('Receiver to tool lines',['Position','Part','Nearest tool line mm'],minima)
# Additional edge check for extremes, with 1 mm Y spacing and hose exit.
rigid=bvh(combine(h+a+cuff))
sides=bvh(combine(f))
vals=[]
for xx in [-125,125]:
 for y in np.arange(30.8,92,.5):vals.append([xx-195,y,dist(rigid,sides,[xx,y,0])])
print('Edges',min(vals,key=lambda v:v[-1]))
table('Idler clearance',['Nozzle X R2 mm','Nozzle Y R2 mm','Loaded head to fixed lift mm'],vals)
placed=shift(h+a+cuff, [vals[np.array(vals)[:,2].argmin()][0]+195,vals[np.array(vals)[:,2].argmin()][1],0])
report(placed,f)
