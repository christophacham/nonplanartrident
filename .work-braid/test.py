from plan import *
from scipy.spatial import cKDTree
def sample(edges):
 return np.vstack([[e.positionAt(u).toTuple() for u in np.linspace(0,1,int(e.Length()*3)+1)[:-1]]for e in edges])
c=sample(ca[:5])
for v in [0,8,16,24,32]:
 q=ed(v);a=sample(q)
 d=cKDTree(c).query(a)[0];k=d.argmin()
 print(v,sum(e.Length() for e in q),d.min(),a[k],a[:,2].max(),[round(min(1/e.curvatureAt(t) for t in np.linspace(.01,.99,60)),2) for e in q])
print('layout',np.load(root/'layout.npz')['outer'])
