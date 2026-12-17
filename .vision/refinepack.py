from pathlib import Path
import csv,zipfile
d=Path('../outputs/R2 250/Camera and light shortlist')
r=list(csv.reader((d/'AliExpress.csv').open()))
with open(d/'AliExpress.csv','w')as f:
 w=csv.writer(f)
 for x in r:
  if x[0] in ['Light supply','Optional dimmer']:continue
  if x[0]=='Camera':x[-1]='B upper right, C rear crossrail and E front left. Test one sensor first for focus, usable field, cable and socket fit.'
  w.writerow(x)
r=list(csv.reader((d/'LED cuts.csv').open()))
if len(r[0])==6:
 with open(d/'LED cuts.csv','w')as f:
  w=csv.writer(f);w.writerow(r[0]+['Zone','Proposed output'])
  for x in r[1:]:
   i=int(x[0][1]);w.writerow(x+(['LEFT','FAN3'] if i in [1,3] else ['RIGHT','FAN4'] if i in [2,4] else ['REAR','FAN5']))
p=d/'Read me.md'
s=p.read_text().split('## First build')[0]
s+='''## Recommended set for minimal duplication

Use **B** for the top and right, **C** for the rear and nozzle, and **E** for front, left and a second nozzle view. Add **D** if the gantry obscures too much of the top. A gives an upper left alternate, and F offers a low right alternate. Leave both in reserve unless their different angle resolves a real obstruction. All six mount positions remain in CAD. The on-machine cameras have not been purchased, fitted or tested.

![All six cameras with a 120 mm square reference part](Object%20views.jpg)

[Compare all sets by object coverage](Object%20coverage.csv) · [Software-controlled lighting](Klipper/Setup.md) · [Klipper include](Klipper/trident_lights.cfg)

## What the scores mean

The original Coverage.csv measures the bed and is useful for first-layer inspection. **Object coverage.csv** answers a different question. It samples the top and four walls at 4 mm spacing with equal area per sample. The tests use three centred rectangular solids (60 × 60 × 80, 120 × 120 × 100 and 80 × 80 × 160 mm), plus the small solid offset by −60 / +50 mm and +60 / −50 mm in XY. Each shape was tested at 48 head locations with the same ideal 96° horizontal 16:9 projection. This is a static optical screen. The top is at Z −205.8 and the bed is omitted from the surface ray calculation. There is no claim that all such poses are reachable. The illustration lowers the bed for context.

Visible counts any unobstructed front-facing surface in frame. Useful excludes sightlines less than 15° above the local surface plane, a judgment chosen to suppress nearly edge-on views. Overlap counts the share of all tested exterior area seen by two or more cameras from those useful angles. It does not measure how much of two video frames looks the same. Mean percentages weight surface samples equally across poses and objects. Worst pose is the lowest useful coverage in a single test. The bottom contact face, interiors and deep recesses are excluded. Real focus, perspective, moving wires, different models, highlights and lens distortion affect results. Even all six did not give perfect simultaneous coverage.

C and E each had a sightline to the point 0.25 mm beneath the tip in the separate 48-pose empty-bed test. This does not guarantee an unobstructed view of the nozzle behind a print. B and D offer complementary top views. B+C+E covered 90.46% of the exterior from useful angles with 4.25% overlap, versus 79.36% and 24.58% for the previous low camera trio C+E+F. Adding D to B+C+E improved useful top coverage from 79.54% to 93.91%.

## Hardware and light cuts

The [DeHong IMX258](https://www.aliexpress.com/item/1005008094258936.html) option is 12MP 120Deg FF. Verify horizontal field in the actual stream mode. Three cameras plus [one roll of 24 V tape](https://www.aliexpress.com/item/1005006418019783.html) total 904.75 kr at the checked prices, excluding ancillary wiring, mounting hardware and host. The earlier manual knob dimmer and separate lighting adapter are omitted for the Octopus-powered design. Confirm all ports, main voltage, protection and supply capacity first. Allow for three matching two-pin fan pigtails and suitable insulated wiring, with one split per zone.

From the first complete marked pad cut at 100, 200, 300, 350, 400 and 450 mm, following the actual copper marks. Three 100 mm pieces and three 50 mm pieces leave 550 mm spare. Back all strips with aluminium and use the diffusers. The installed wedges are 20 mm longer than the tape for screw access. Test the light and heat on the real machine before production use.
'''
p.write_text(s)
with zipfile.ZipFile(d.parent/'Trident - AliExpress shortlist.zip','w',zipfile.ZIP_DEFLATED) as z:
 for f in sorted(d.rglob('*')):
  if f.is_file():z.write(f,str(f.relative_to(d)))
with zipfile.ZipFile(d.parent/'Trident - AliExpress shortlist.zip') as z:print(z.namelist(),z.testzip())
