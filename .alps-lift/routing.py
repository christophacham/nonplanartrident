from motion import *
from scipy.spatial import cKDTree
from tethers import _points
def atm(x,y,z,i,active,full):
 p=[[x,y+51,121],[x,y+71,121],[x+9,y+102,124],[x+37,y+134,139],[x+96,y+151,153],[125,342,180]]
 if not full:p=p[:4]
 d=np.r_[0,np.cumsum(np.linalg.norm(np.diff(np.array(p),axis=0),axis=1))]
 q=CubicSpline(d,p,bc_type='natural')(np.linspace(0,d[-1],908));tree=cKDTree(q)
 rows=[]
 for j in range(5):
  p0=_points(j,x,y,0,True,.4) if active and j==i else _points(j,tips[j],64,z,False,.4)
  for n,o,r in [('ptfe',0,2.05),('loom',OFFSET,2.45)]:
   gap=tree.query(p0+o)[0].min()-r-9.27
   rows.append((round(gap,4),j,n))
 return min(rows)
for z0,y0 in [(0,64),(198,168),(198,156)]:print('Displayed path',z0,y0,atm(0,y0,z0,2,True,True),flush=True)
rows=[]
for t in np.arange(0,16.001,.05):
 z,x,y,bz=key(t,way);a=t<4.13 or t>=7.2
 rows.append((*atm(x,y,z,2 if t<4.13 else 1,a,False),t))
print('Short animation path min',min(rows),flush=True)
