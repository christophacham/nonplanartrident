from pathlib import Path
import csv,zipfile,shutil,hashlib
out=Path('../outputs/R2 250/Daylight installed')
for k in ['L1 shoe.stl','L2 shoe.stl']:
 assert (out/k).read_bytes()==(Path('backup80B')/k).read_bytes()
 (out/k).rename(Path('before')/k)
(out/'80D Daylight camera clearance.step').rename('before/80D Daylight camera clearance.step')
shutil.copyfile('backup80B/Camera check.jpg',out/'Before - 80B.jpg')
s=Path('backup80B/Read me.md').read_text()
s=s[:s.index('Search Main')].replace('80B Internal Daylight','80D Daylight camera clearance').replace('b63e3b04c0aa5e1e7d7c3f94','a7605c7ea38672e9d99d0dd4').replace('80C routing feature','80E routing feature').replace('ab6a96bec2fdf5d4830287a2','dfe0d5ccf9ef9dea8ce8550f')+'''Main uses 80D as one rigid lighting unit. The earlier 80 and 80B instances are suppressed. The native electrical data is in 80E. Use DL80D 3 Channels in 80D to adjust interior points. Wires DL1, DL2 and DL3 each have a positive and a return. The CSV files contain the same coordinates by ID. The STEP with wires has 34 valid solids after round-trip import. The hardware-only STEP contains 28 solids.

## Fit

Keep three 270 mm boards. Print one each of the left hood, the F1, F2, R1 and R2 shoes, the 158 mm front recess and the 184 mm right recess. The shorter lengths refer only to baffles. Reorient the prototype meshes before slicing. The one-piece left hood is 288 mm long. Its rear and front mounting centres are at Y 256 and 63.1765 mm respectively on X −390. It bolts to the top of the left 2020 extrusion. Allow at least 26.3 mm of headroom above the bare frame before adding a lid, plus any assembly tolerance. The hood moves the LED out of the rear camera view and covers the final section of the internal lead. Feed the lead inside the front opening before fitting the board. Account for cable and solder clearance. Mount the shorter baffles with nominal 0.2 mm insulating tape.

Board reference centres in mm and aim below horizontal

| Location | X | Y | Z | Aim |
|---|---:|---:|---:|---|
| Left | −369 | 162 | −5 | 48° inward |
| Front | −179 | 0 | −53 | 42° inward |
| Right | 0 | 165 | −65 | 35° inward |

## Optical checks

Compare Before - 80B.jpg and Camera check.jpg. The coral overlay marks visible kit geometry at the central head pose using the local CAD scene. Camera C fell from 24.38% to 0.011% of frame pixels. A small portion of the feed wire remains in the background. Direct camera-to-target segments were tested against all 34 new solids with 63,001 XY samples at Z −205.7 plus 47,628 bed targets over three level planes at Z −205.65, −285 and −400. No new light, fastener or wire intersected those segments for C, E, F or G. This tests added obstruction only. It does not imply that the frame, print or head leaves every target visible. Local camera and chassis meshes were used, not live video or the full tilted Y120 assembly.

Nominal lenses C 3.85, E 3.75, F 3.50 and G 4.35 mm with a 5.6 mm wide 16:9 pinhole model. No emitter centres in direct view at nominal zoom. The 2.8 mm wide setting exposes some emitters to E and G. Check reflections and actual image framing. Closest sampled CPAP surface distance to the hood was about 7 mm. This was a vertex sample, not a guaranteed clearance.

'''+s[s.index('The feed follows'):s.index('The brackets slide')]+s[s.index('Board shape'):]
s=s.replace('143.1 / 142.5','131.5 / 130.6').replace('168.3 / 167.2','184.6 / 184.5')
s=s[:s.index('Local screening found')]+s[s.index('Verify the actual cutter'):]
(out/'Read me.md').write_text(s)
with open(out/'Sightlines.csv','w') as f:
 a=csv.writer(f);a.writerow(['Camera','Focal length mm','Nozzle grid points','Blocked by 80D','Bed grid points','Blocked by 80D','Visible lighting pixels at central pose of 2073600','Direct emitter centres at nominal zoom'])
 for k,l,n in zip('CEFG',[3.85,3.75,3.5,4.35],[221,2879,333,12]):a.writerow([k,l,63001,0,47628,0,n,0])
with zipfile.ZipFile(out.with_suffix('.zip'),'w',zipfile.ZIP_DEFLATED)as z:
 for p in out.iterdir():z.write(p,p.name)
with zipfile.ZipFile(out.with_suffix('.zip'))as z:print(z.testzip(),len(z.namelist()))
