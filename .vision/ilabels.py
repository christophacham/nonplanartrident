from imxpose import *
from pathlib import Path
import csv
out=Path('../outputs/R2 250/IMX415 CEF')
with open(out/'Setup.csv','w') as f:
 w=csv.writer(f);w.writerow(['Camera','Frame face','Screw 1 below top mm','Screw 2 below top mm','Lens X','Y','Z','Yaw deg +Y toward +X','Pitch down deg','Start focal length mm','Ideal HFOV deg','Ideal VFOV deg','Near tip mm','Centre mm','Far tip mm','Horizontal scene width at 250 mm','Aim X at 250 mm','Aim Y','Aim Z'])
 for k in setup:
  p,a,b,m=setup[k];P,R=axes(k)
  tip=np.array([[x,y,-205.45]for x in (-320,-70)for y in (30.8,280.8)])
  d=np.linalg.norm(tip-P,axis=1)
  vals=[*p,a,b,m,*np.degrees(2*np.arctan(np.array([2.784,1.566])/m)),d.min(),np.linalg.norm([-195,155.8,-205.45]-P),d.max(),250*5.568/m,*(P-R[:,2]*250)]
  w.writerow([k,*{'E':['Front left facing front',189,239],'F':['Front right facing front',70,120],'C':['Rear left facing left',65,115]}[k],*np.round(vals,2)])
