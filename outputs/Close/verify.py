from simple import *
V=[]
for file in Path('.').glob('*.step'):
 a=cq.importers.importStep(str(file)).val()
 print(file,len(a.Solids()),a.isValid(),bbox(a),a.Volume(),flush=True)
 assert a.isValid() and len(a.Solids())==109
 V.append(a.Volume())
assert np.ptp(V)<.1
