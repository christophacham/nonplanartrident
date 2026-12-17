from pathlib import Path
import shutil,zipfile,os,json,re,trimesh as tr
out=Path('../../outputs/R2 250/Curved front')
stage=Path('openpack')
old='Fit sample - left corner and USB guide.stl'
for a,b in [('view','Installed'),('joint','Corner'),('face','Front')]:
 shutil.copyfile('../flush/final/simple'+a+'.png',stage/(b+'.png'))
for name,target in [('OpenTrace.png','USB paths.png'),('OpenEntry.png','USB guide.png'),('OpenBare.png','Open back.png')]:
 shutil.copyfile(name,stage/target)
for src in out.iterdir():
 if src.name!=old and not (stage/src.name).exists():shutil.copyfile(src, stage/src.name)
rep=json.loads(Path('recheck/result.json').read_text())
assert rep['return_code']==0 and not rep['sliced_plates'][0]['warning_message']
p=rep['sliced_plates'][0]
print(p['total_predication']/3600,p['filaments'])
assert p['triangle_count']==68374
prior=(out/'Read me.md').read_text()
s=prior.split('## Closed ends')[0].split('## Open USB route')[0]+'''## Open USB route

**Only the front skirt changed.** Keep the matching half-hex corners, pads, feet, screen and fasteners. The back is open to the electronics bay. The lower rail has a smooth rest for the leads and the front honeycomb conceals the wiring. Nothing projects beyond the rail.

![Inside the front before the change, with the back open and with four cables](USB%20routing.png)

Plug in the USB leads and lay them in from the rear. Leave a relaxed curve over the lower rail and secure the bundle to the existing deck tie points. Leave enough slack to service the display. Check your plug bodies, strain reliefs, cable bend radii and bottom cover before final assembly.

[Empty opening](Open%20back.png) · [Four 5 mm leads](USB%20guide.png) · [Transparent view](USB%20paths.png)

## Print on the H2S

| Bambu Studio project | Contents | Estimated time | Estimated material |
| --- | --- | ---: | ---: |
| [Front](H2S%20-%20curved%20front.3mf) | One black skirt with red line | 10 h 17 min | 244 g |
| [Corners](H2S%20-%20black%20corners.3mf) | B left and A right, for a first build | 2 h 42 min | 66 g |

Both plates use the H2S 0.4 mm nozzle, ASA, 0.20 mm layers, four walls, 22% gyroid, a 6 mm brim and automatic supports from the build plate. The front occupies 274 × 256 × 62.3 mm before brim and supports. The [single-color STL](Front%20-%20one%20color.stl) has the same print orientation. The front project assigns black to filament 1 and red to filament 3.

Bambu Studio completed the slice. Its command-line log flagged T65535 during the machine’s final filament unload. These editable projects contain no G-code. Re-slice with your installed H2S profile, confirm filament mapping and check the unload sequence and support preview.

## Fit and assembly

1. Try the [left section](Fit%20sample%20-%20left%20corner%20and%20open%20USB.stl) with the B corner and your plugs. Remove supports from the screw recesses. Left and right refer to the view from the front.
2. On a first build fit the black corners before the grille. The corner M3 frame screws sit 168 mm either side of centre. Reach them from the open side with the short leg of a hex key. The pad seat blocks access from below. Reuse the red pads, rubber feet and hardware. The pad STLs are spares.
3. Position the sliding nuts at ±86 mm and ±147 mm from centre. The display retains its 103.7 × 51 mm fastener pattern and 35° angle. Fit the display, route the leads as shown above and attach the skirt.

## CAD checks

Onshape found no interference between the revised front, the two corners and the two pads. The smallest modeled gap to each corner is 0.20 mm. The ends remain closed on both sides.

The four 5 mm cable models cleared the exported skirt at every 0.5 mm step over 48.5 mm of rearward travel. This checks access for the cable jackets. The nearest modeled plug has 2.78 mm clearance when seated. The real cables and printed fit still need a physical check.

Local solid checks found no overlap of the revised skirt with the modeled display, Pi, deck, nearby bay equipment or frame parts checked. Earlier checks elsewhere in the printer flagged contacts at the rear corner, supplies, hardware and electronics. Those are outside this change. The original M5 inserts and three M3 pad screws per foot still use undersized holes.

## Editing in Onshape

Use **51 Honeycomb skirts** for the finished part. Edit **R2 curved front and corners** for the display accent and length. [01 Colors](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/fd1bffedce414be02abb6686) controls mainRGB, accentRGB and swapColors.

[51A](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/ff88cafab2f14e5bfd1e9485) builds the open route in **openCableRoute** using the opposite wing for symmetry. [51B](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/65c2e02e07e8b306e1d3f2ce) remains the imported base and still shows its original geometry. Tab 52 contains the display and four jacket models. Their ends mark the limit of the CAD check inside the bay.

The five-part STEP combines the four Onshape corner and pad solids with the locally built open front. It reopens as five valid solids. The single-color front STL comes from Onshape. The two-color project separates the main body and accent. All six STLs were checked for closed meshes. The left corner uses the previously repaired export.

The earlier slim design is preserved in **V3 - Slim front and original R2 feet**. Branch from V3 to recover that design and its corner groups.

Adapted from the project's Voron Trident R2 models. See the included Voron license.
'''
(stage/'Read me.md').write_text(s)
for src in stage.glob('*.stl'):
 m=tr.load(src);print(src.name,m.is_volume,round(m.volume,1));assert m.is_volume and m.nondegenerate_faces().all() and m.unique_faces().all()
 if src.name=='Front - one color.stl':assert abs(m.volume-176947)<12
for src in stage.glob('*.3mf'):
 with zipfile.ZipFile(src) as z:
  assert z.testzip() is None and not any(n.endswith('.gcode') for n in z.namelist())
for link in re.findall(r'\]\(([^)]+)\)',s):
 if not link.startswith('https://'): assert (stage/link.replace('%20',' ')).exists()
assert old not in [f.name for f in stage.iterdir()]
assert len(list(stage.iterdir()))==19
fp=out.parent/'R2 curved front - H2S.zip'
with zipfile.ZipFile('opened.zip','w',zipfile.ZIP_DEFLATED,compresslevel=5) as z:
 for src in sorted(stage.iterdir()):z.write(src,'R2 curved front/'+src.name)
with zipfile.ZipFile('opened.zip') as z:print('Contents',len(z.namelist()));assert z.testzip() is None
if fp.exists() and not Path('prior-closed.zip').exists():shutil.copyfile(fp,'prior-closed.zip')
if (out/old).exists():shutil.move(out/old,Path('previous-sample.stl'))
for src in stage.iterdir():shutil.copyfile(src,out/src.name)
os.replace('opened.zip',fp)
index=out.parent/'Read me.md'
desc=index.read_text()
start=desc.index('In folder 50,')
end=desc.index('The [V3 slim front]',start)
desc=desc[:start]+'''In folder 50, use **51 Honeycomb skirts** for the finished front. The 51A Feature Studio opens the back for four USB leads, adds the accent and sets the frame and corner clearances. 51B is the imported base. The display and cable references remain in 52. If you have the matching half-hex corners, only the front skirt needs reprinting. Reuse the red pads.

'''+desc[end:]
index.write_text(desc)
assert set(x.name for x in stage.iterdir())==set(x.name for x in out.iterdir())
with zipfile.ZipFile(fp) as z:
 for f in out.iterdir():assert f.read_bytes()==z.read('R2 curved front/'+f.name)
print(fp,fp.stat().st_size)
