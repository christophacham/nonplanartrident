from fit import *
exec(open('B/audit.py').read().split('def rnd')[1].split('if __name__')[0].join(['def rnd','']))
from scipy.spatial import cKDTree
for k,p in routes().items():
 if k.endswith('N'):continue
 a=curve(p);b=curve(routes()[k[:-1]+'N']);d=cKDTree(b).query(a)[0];print(k,d.min(),a[d.argmin()])
