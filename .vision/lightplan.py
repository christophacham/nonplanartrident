from pathlib import Path
import csv, numpy as np, zipfile
d=Path('../outputs/R2 250/Camera and light shortlist')
d.mkdir(exist_ok=True)
with open('counts.csv') as fin,open(d/'Coverage.csv','w') as file:
 w=csv.writer(file)
 a=np.load('emptyset.npy')
 for i,line in enumerate(csv.reader(fin)):
  if i==0:w.writerow(line+['Lowest empty CAD level %','Mean two views empty CAD level %']);continue
  m=a[:,['ABCDEF'.index(j) for j in line[0]]].sum(1)
  w.writerow(line+[round((m>0).mean(1).min()*100,2),round((m>1).mean()*100,2)])
with open(d/'LED cuts.csv','w') as file:
 w=csv.writer(file);w.writerow(['Station','Frame position','Installed range mm','Tape start mm','Tape end mm','Length mm','50 mm sections'])
 a=0
 for k,loc,rr,mm in [('L3','Front left','X -327 to -227',100),('L4','Front right','X -163 to -63',100),('L5','Right middle','Y 137 to 237',100),('L1','Left forward','Y 23 to 73',50),('L2','Right forward','Y 23 to 73',50),('L6','Right rear','Y 308 to 358',50)]:
  w.writerow([k,loc,rr,a,a+mm,mm,mm//50]);a+=mm
 assert a==450
rows=[
 ('Camera','1005008094258936','DeHong 12MP 120Deg FF',3,289,'Try E and F first. Add rear C for full test set. Confirm USB-A lead, pitch and pinout with seller.'),
 ('Strip','1005006418019783','2pin Wire Natural / 24V 480LED 1m',1,37.75,'KISUFU 8 mm, 4000–4500 K, 50 mm cut interval, three 100 mm and three 50 mm pieces.'),
 ('Light supply','1005009725551414','DC 24V / 1A / EU Plug',1,65.82,'Omit if a suitable protected 24 V rail already exists. Check low-voltage plug and polarity.'),
 ('Optional dimmer','1005008862153769','DIM Knob Controller V1-KN',1,64.50,'Optional global adjustment. PWM banding must be tested in video.'),
 ('Optional hardware','32969042589','M3 (50pcs), 8mm',1,19.90,'ISO 7380. Use 18 screws for three cameras and six lights.'),
 ('Optional hardware','1005008147125860','20-M3 50PCS',1,29.07,'Confirm slot and nut seating before tightening.'),
 ('Conditional USB lead','1005005277214199','5P 1.0MM 1.5 meter',3,52.80,'Only if a lead is missing and the pin order, key and pitch are verified with DeHong.'),
 ('Host option 1','4000570501543','XCY X26A Intel Core i7-5500U / 8G RAM 256G SSD WiFi',1,2303,'For simple streaming. Includes power adapter.'),
 ('Host option 2','1005005543820219','Yohirs i5 1235U DDR4 / 16G RAM 512G SSD / EU',1,5772,'Extra compute for analysis. Seven claimed USB sockets.')]
with open(d/'AliExpress.csv','w')as f:
 w=csv.writer(f);w.writerow(['Item','AliExpress','Variant','Qty','NOK each','NOK line','Notes'])
 for name,id,opt,num,pr,note in rows:w.writerow([name,'https://www.aliexpress.com/item/'+id+'.html',opt,num,pr,round(pr*num,2),note])
(d/'Read me.md').write_text('''# Trident R2 250 · Camera and light shortlist

[AliExpress parts](AliExpress.csv) · [Cut list](LED%20cuts.csv) · [All 63 nonempty camera combinations](Coverage.csv)

Prices observed on the Norway storefront on 15 December 2026. Exclude tax, shipping and checkout adjustments. The host rows are alternatives. Nothing was ordered. The DeHong option replaces the 3DO purchasing suggestion. The CAD remains a mechanical reference for the earlier camera. Verify a sample before printing all cradles. Do not use an assumed 3DO pinout for a DeHong board.

## First build

Use E and F under the left and right front idlers for opposite low-angle views. Add C under the rear crossrail to see behind a part. If a higher plan view matters, add D above the front. Start with two cameras and one roll. Three cameras plus tape cost 904.75 kr. A separate supply adds 65.82 kr. No separate hub is assumed. Confirm that native MJPEG works simultaneously on your host.

From the first complete marked pad on the 1 m reel, cut at 100, 200, 300, 350, 400 and 450 mm, following the manufacturer's copper cut marks. Leave 550 mm in reserve. Attach each 8 mm strip to the same length of aluminium backing in the angled fixture. The printed wedge extends 10 mm beyond each end for mounting. Connect the six sections in parallel to protected 24 V DC with matching polarity. The seller lists 9–11 W/m, giving 4.05–4.95 W total. Allow for extra two-conductor wire, connections, retention, low-voltage connector and insulation. The six sections require six feeds. Start at full output and test for banding before adding a dimmer. Check reel temperature rating for the heated chamber.

## Reading the results

Each set uses the revised C coordinates in the original R2 motion study. The test samples 48 head positions, 2,601 nominal points over the 250 mm square and 96° horizontal rectilinear views. A 120° label on a lens does not establish its horizontal view. The nozzle metric tests the point 0.25 mm below the tip with the bed at its level limit, with no printed object present. Tilt is the minimum over all poses and four 12° directions. Near level uses a hypothetical 0.2 mm gap. The test block is 60 × 60 × 80 mm, with its footprint excluded. The scores measure lines of sight, not focus, image quality, or reachable bed poses. They do not imply that every object surface is visible. Verify cold clearances, temperatures and actual images before running.

The ERYING listing is omitted from the purchase totals. Its CPU-Z photograph shows ES and the 1,653 kr listing is for a motherboard and onboard processor. No retail CPU or 32 GB bundle was established.
''')
with zipfile.ZipFile(d.parent/'Trident - AliExpress shortlist.zip','w',zipfile.ZIP_DEFLATED)as z:
 for p in sorted(d.iterdir()):z.write(p,p.name)
with zipfile.ZipFile(d.parent/'Trident - AliExpress shortlist.zip')as z:print(z.testzip(),z.namelist())
