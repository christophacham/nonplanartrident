from geo import *
from scipy.spatial import cKDTree
def samples(p,r):
 return np.vstack([[e.positionAt(i).toTuple() for i in np.linspace(0,1,int(1+e.Length()*12)+1)]for e in bends(p,r)])
pts=[]
for j,p in enumerate(leadpts()):
 u=samples(p,.5)
 for n,r,v in routes()+pts:
  w=samples(v,r)
  d,l=cKDTree(w).query(u);i=d.argmin()
  if d[i]<r+.76:print(j,n,round(d[i]-r-.5,3),u[i].round(2),w[l[i]].round(2))
 pts.append(('MZ'+str(j),.5,p))
 for nn,g in [('stay',support()),('adapter',side()),('tie1',strap(-180)),('tie2',strap(-220))]:
  m=tube(p,.5).intersect(g)
  if m.Volume()>.0001:print(j,nn,bounds(m).round(2))
