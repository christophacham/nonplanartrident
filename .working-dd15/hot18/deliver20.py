from catalog20 import *
from math import tan,radians
import zipfile
notes = dict(zip(codes20,[
'Existing rear mounting pattern. V20 adds clearance around the upper pilot only.',
'Heater faces forward. Check cable bends in this orientation.',
'Simplified integration model. Rear cartridge gap is only 0.41 mm.',
'Fused coldside and nozzle reference. Check exact nozzle and sock variant.',
'V6 nozzle in the TZ-V6 v2 reference.',
'Standard ACE, without extender.',
'First-generation HF. Open surfaces in source CAD. Route leads separately.',
'Revo Voron coldside, CHC-V heater and Volcano nozzle.',
'Short air-cooled module. Sock limits the cone.',
'Custom blank. Air estimate from ALPS body with probe hardware omitted. Confirm delivered hardware.',
'ACE with separate MZE and V6 nozzle. Stock block sock only. Verify extender stack.',
'First-generation UHF. Open surfaces in source CAD. The straight cable model conflicts with surrounding parts and needs rerouting.',
'Source CAD has an invalid body. Verify the 62.70 mm stack against the 61.80 mm seat.',
'Stop before printing. Lead geometry overlaps the high fan frame by about 0.38 mm.',
'Long air-cooled module. Sock limits the cone.'
]))
def gap(k,field):return data20[k]['gaps'][field][0]
def limiter(k):return 'Front cover' if data20[k]['cone'][1]==front(k) else 'Hotend / sock'
if __name__=='__main__':
 with (dest/'DD20 - Measurements.csv').open('w',newline='',encoding='utf-8-sig') as f:
  w=csv.writer(f)
  w.writerow(['ID','Hotend','Mount','Fan','Fan center Z mm','Mount face Z mm','Tip local X mm','Tip local Y mm','Tip local Z mm','Nominal tip below face mm','Assembly slope deg','Limiting part','Hotend alone deg','Left duct gap mm','Right duct gap mm','Rear gap mm','Fan frame gap mm','Cover gap mm','Master tip X mm','Master tip Y mm','Master tip Z mm','Master ring Z mm','Model notes'])
  for k in codes20:
   x,y,z=pos(k)
   w.writerow([code(k),name20[k],mount20[k],style[fps[k]],35.494+fps[k],seat[k],round(dX[k],4),0,round(dZ[k],4),round(seat[k]-dZ[k],4),round(ac[k],2),limiter(k),round(data20[k]['hot'][0],2)]+[round(gap(k,l),3) for l in ('duct33','duct34','stock10','stock32'+('_'+str(fps[k]) if fps[k] else ''),front(k))]+[round(x+dX[k],4),y,round(z+dZ[k],4),round(z+dZ[k]+37.25*tan(radians(ac[k])),4),notes[k]])
 assert len(list(csv.reader((dest/'DD20 - Measurements.csv').open(encoding='utf-8-sig'))))==16
 review=dest/'Prototype parts'
 review.mkdir(exist_ok=True)
 for n,i in [('01 Bambu upper mount - pilot relief','v20/baseB'),('10 HeatCore Air upper mount - adapted blank','v20/baseH'),('Middle fan - wave cover','v20/front6'),('High fan - wave cover','v20/front20')]:
  body=rd(i)
  assert body.isValid() and len(body.Solids())==1
  out=review/(n+'.step')
  body.exportStep(str(out))
  test=cq.importers.importStep(str(out)).val()
  print(n,test.isValid(),len(test.Solids()),abs(test.Volume()-body.Volume()))
  assert test.isValid() and len(test.Solids())==1 and abs(test.Volume()-body.Volume())<.1
