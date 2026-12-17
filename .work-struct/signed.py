from pathlib import Path
import numpy as np,csv,os,json
p=Path(os.environ['REV'])
d=p/'Analysis'
allrows=sorted([json.loads(f.read_text()) for f in d.glob('*.json')],key=lambda y:(y['part'],y['case'],y['mesh_mm']))
with (d/'Component results.csv').open('w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=allrows[0].keys());w.writeheader();w.writerows(allrows)
with (d/'Onshape linear static.csv').open('w',newline='')as f:
    w=csv.writer(f);w.writerow(['Test name','Input MPa','Nominal force N on 100 mm2','Onshape max displacement mm','Model'])
    for n,l,m in [('Bench 100 N',100,.109),('25% box 33.76 N',33.76,.03685),('Solid 85.51 N',85.51,.09335),('134 N equiv',134,.146)]:
        w.writerow([n,l/100,l,m,'5G fixed support, bonded aluminium mandrel and carrier'])
for fil in ['old-base-0.68','new-base-0.68','front-base-1.55','frontW-base-1.55','back-base-1.55','rearFinal-base-1.55','hub-base-1.0','cap-base-0.37','cap-one-0.37']:
    ref=np.load(fil+'.npz')
    h={k:np.asarray(ref[k],dtype='float32' if ref[k].dtype.kind=='f' else 'int32') for k in ref.files}
    np.savez_compressed(d/(fil+'.npz'),**h)
    assert np.isfinite(h['u']).all()
print(len(allrows), 'simulations')
