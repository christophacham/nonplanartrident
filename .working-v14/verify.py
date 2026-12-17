from concept import *
import csv
e=cq.importers.importStep(str(dest/'V14 cartridge and cable.step')).val().Solids()
assert len(e)==30 and all(v.isValid() and v.Volume()>0 for v in e)
print('STEP readback',len(e))
m=tm.load_scene(dest/'Trident with V14 wiring.glb')
print('assembly groups',len(m.geometry))
for n in ['V14 - Keyed plunger','V14 - Servo extension','V14 - Rear panel grommet','V14 - Rear cable saddle 4','V14 - Return spring']:
 print(n,m.geometry[n].bounds.round(5).tolist())
rows=list(csv.DictReader((dest/'V14 motion samples.csv').open()))
print('samples',len(rows),rows[-1])
