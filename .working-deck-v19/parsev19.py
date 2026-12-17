from survey import *
for idx in range(1,5):
 m=tr.load(f'baseline{idx}.stl');s=m.copy()
 s.apply_transform(np.diag([-1.,1.,-1.,1.]))
 s.apply_translation([-195,-195,-500])
 print(idx,s.bounds.round(4),s.is_volume,len(s.split()))
 s.export('orientation%d.stl'%idx)
import json
data=json.load(open('../outputs/BLDC hex deck/CAD source/lattice.json'))
print(len(data['cells']),len(data['portals']))
