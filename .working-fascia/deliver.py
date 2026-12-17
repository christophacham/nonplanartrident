from pathlib import Path
import zipfile,shutil,json
import trimesh as tr
import xml.etree.ElementTree as et
p=Path('../outputs/R2 250');out=p/'Slim front'
coupon=tr.load('coupon.stl')
coupon.apply_translation((0,0,-coupon.bounds[0,2]))
coupon.export(out/'USB guard - fit sample.stl')
for m in out.glob('*.stl'):
 v=tr.load(m)
 assert v.is_volume and len(v.split(only_watertight=False))==1
for m in out.glob('*.3mf'):
 with zipfile.ZipFile(m) as z:
  assert not z.testzip()
  assert not any(n.endswith('.gcode') for n in z.namelist())
  for n in z.namelist():
   if n.endswith(('.xml','.model','.rels')):et.fromstring(z.read(n))
  d=json.loads(z.read('Metadata/project_settings.config'))
  assert d['printer_model']=='Bambu Lab H2S'
  print(m,d['printer_settings_id'],d['filament_colour'])
for tag in ['full','simple']:
 j=json.loads(Path(f'validate-{tag}/result.json').read_text())
 assert j['return_code']==0 and j['sliced_plates'][0]['warning_message']==''
 print(tag,j['sliced_plates'][0]['filament_change_times'])
(out/'Read me.md').write_text('''# R2 250 · Slim front with covered USB routing

[Open the printer](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/e1fc7d536dc0dd2fdafa8b66) · [Skirt](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/372e940e246e6f68dff38405) · [Geometry](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/ff88cafab2f14e5bfd1e9485) · [Pi and cable models](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/d4ec93d0a7e0996234254813)

![Exterior of the one-piece front](Cover.png)

The front retains the 35° display and shifts the entire display and Pi 9 mm inward and 1 mm down. The angled centre now projects 72.5 mm beyond the front extrusion. The previous front projected 81.4 mm. The flat wings match the 25 mm honeycomb pitch. A closed hood on the left replaces several openings. Its three slashes are shallow grooves. Solid volume drops from 199.2 to 146.1 cm³, about 27%. Actual filament use also depends on supports and color changes.

## Bench fit

**Start with USB guard - fit sample.stl.** This 90.4 × 87 × 47.2 mm cut section includes the plug saddle, covered passage, middle support and outlet. It is a separate test print. It omits the display and its mounting rails. Inspect for overhangs and remove any supports from the passage before testing.

1. Test that all four leads can be fed through the guard before the screen is installed. The channel is integral. Route the smaller connector end first if needed. Check the actual molded plugs and strain relief lengths against the hardware model.
2. Rest the plug stack on the sloped saddle. Pre-thread a cable tie up to 3.6 mm wide through the two slots by the saddle. Keep the lock clear of the board and leave the wire jackets free of compression.
3. Follow the bend to the four 6 mm wide lanes on 7 mm centres. Each takes one lead up to Ø5 mm. The shortest sampled centreline radius is 25.6 mm. Check the minimum bend radius of the actual cables. Use a second tie up to 3.6 mm wide through the two slots beside the lanes. Check that neither tie pulls at a port and that the underside closes without pinching.
4. Continue from the tray to the deck tie points inside the bay. The cable models end at the 41 mm rear edge of the tray. Their destinations and remaining lengths have not been modeled.
5. Retain the four display fasteners on the original 103.7 × 51 mm pattern. The outer frame holes stay 147 mm either side of the printer centre. Move the inner pair of M3 T-nuts out from 60 to **86 mm** either side. Check screw length, tool access and the two front clips during dry assembly.

![Transparent view of the four nominal jacket paths](Cable%20path.png)

The cable colors in these illustrations identify the four routes. The live fit models are dark. In the [rear view](Cable%20guide.png) the free ends mark the boundary of the study. The four cables sit on the tray and the guard blocks the exterior view. Two ties are required for retention. The ties are not included in the CAD check.

## Choose one print file

| H2S project | Appearance | Filament changes | Estimated total | Estimated ASA |
|---|---|---:|---:|---:|
| H2S - full red trim.3mf | Matches the red bezel, wing lines and wraparound hood stripe in Main | 120 | 11 h 43 min | 227.8 g |
| H2S - black hood stripe.3mf | Same geometry with the short wraparound stripe in black | 16 | 9 h 18 min | 201.6 g |

Both projects are editable and contain one two-color skirt. Use **slot 1 for black and slot 3 for red** in the project. Map these to the actual spools in Bambu Studio. The other two entries in the existing deck profile are unused. The single-color STL is the same front in print orientation. The STEP is a single installed solid in the R2 frame coordinates.

On the [H2S build area](https://blog.bambulab.com/h2s-the-ultimate-single-nozzle-3d-printer-now-bigger-than-ever/), the 347 mm part fits diagonally without splitting. The project lays the screen face upward with a 42.5° rotation across the bed. The part envelope is 275.4 × 257.5 × 75.9 mm. Bambu Studio 2.9.2.65 sliced both projects using the existing H2S 0.4 mm Bambu ASA setup, textured PEI, 0.20 mm layers, four walls, 22% gyroid, 6 mm brim, prime tower and automatic build-plate-only supports. Slice results returned success. The command-line parser logged an invalid T65535 command in the stock end-of-print AMS unload sequence. No generated G-code is supplied. Re-slice with your installed printer profile, check the unload sequence, support access inside the hood and first-layer adhesion before printing.

## Editing and checks

In 51 Honeycomb skirts, edit **R2 slim front 1** to change the bezel and wing accents. The [shared colors](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/fd1bffedce414be02abb6686) control both. Keep **R2 inset display 1** in 52 paired with the slim front. Suppress **R2 USB cable paths 1** to hide the four fit models. They are excluded from the printable files. The 51A Feature Studio holds the guard profiles and wire paths.

Onshape reported no cross-group interference between the front, 52 display and cables, R2 chassis and deck. A second check with both side skirts and bay equipment also reported none. The nominal Ø5 mm routes had about 1.95 mm minimum sampled jacket separation. This is a static model. Cable flexibility, connector insertion, hand access, thermal performance and real assembly tolerances still need a physical fit check.
''')
guide=p/'Read me.md'
h=guide.read_text()
if '## Slim front and USB routing' not in h:
 h=h.replace('## Change the print colors','''## Slim front and USB routing

[Front design and fit notes](Slim%20front/Read%20me.md) · [Covered front in Onshape](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/372e940e246e6f68dff38405)

In folder 50, **51A Slim front** drives the front in 51 and the paired inset and four USB checks in 52. The original 51 and 52 STEP files remain the pre-feature imports. Use the Slim front folder for the revised STEP, H2S projects, cable fit sample and illustrations. The updated front clears the previously flagged front corner and clip contacts in the targeted checks. The other historical findings below still require separate review.

## Change the print colors''')
 guide.write_text(h)
target=p/'R2 slim front and USB guide.zip'
with zipfile.ZipFile(target,'w',zipfile.ZIP_DEFLATED) as z:
 for f in sorted(out.iterdir()):z.write(f,'Slim front/'+f.name)
with zipfile.ZipFile(target) as z:assert z.testzip() is None
print(target, target.stat().st_size)
