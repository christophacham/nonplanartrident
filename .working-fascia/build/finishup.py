from pathlib import Path
import json,re,trimesh as tr,zipfile,os,shutil
from urllib.parse import unquote
p=Path('upgrade')
root=Path('../../outputs/R2 250')
out=root/'Matched skirts'
out.mkdir(exist_ok=True)
for f,n in [('final/assembledrear','Rear and side'),('final/assembled','Front and side'),('final/jointcut','Rear corner'),('final/sidefinish','Concealed mounts'),('view0','Fan assembly')]:
 shutil.copyfile(f+'.png',p/(n+'.png'))
url='https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/'
s=f'''# Trident R2 250 · Matching rear corners and concealed fan mounts

[Main assembly]({url}e1fc7d536dc0dd2fdafa8b66) · [51 Skirts]({url}372e940e246e6f68dff38405) · [53 Hardware]({url}2af9d1fde7245b2a020db14b) · [Installed printed parts](Rear%20and%20sides%20-%20installed.step)

![Rear and side of the R2 with the matched corners and black screens](Rear%20and%20side.png)

Keep the curved front, screen and cable route. Use these side and rear parts together. The previous side grilles use through-screws and cannot take the new clamps. Left and right refer to the view from the front. Images are CAD renders.

## Parts and hardware

| H2S project | Print once per plate | ASA estimate | Time |
| --- | --- | ---: | ---: |
| [01 Left](01%20-%20Left.3mf) | Left grille and three left clamps | 103 g | 5 h 04 min |
| [02 Right](02%20-%20Right.3mf) | Right grille, three right clamps and two spacer frames | 106 g | 5 h 16 min |
| [03 Rear](03%20-%20Rear.3mf) | Rear grille with original connector cutouts | 107 g | 5 h 15 min |
| [04 Mesh](04%20-%20Mesh.3mf) | Two long and two short black screens | 13 g | 1 h 28 min |
| [05 Rear corners](05%20-%20Rear%20corners.3mf) | Same A/B pair as the front, installed after rotating 180° | 66 g | 2 h 42 min |

Use 16 Voron M3 heat-set inserts (5 mm OD × 4 mm long), 12 M3 × 30 socket-head screws for the clamps and four M3 × 5 socket-head screws for the side mesh ends. Set aside the old M3 × 6 fan screws. Allow thin removable 0.2 mm adhesive strips along the solid borders of the two small rear screens. The adhesive is an assembly allowance and is not modeled.

Use the supplied orientations. The grilles and clips use a 0.4 mm H2S nozzle, 0.20 mm layers, four walls, five top and bottom layers, 40% gyroid and a 4 mm brim. The mesh has four layers and uses Arachne with no brim. Plates 01–04 sliced with supports off. Plate 05 retains the previous corner settings with supports and 22% gyroid. Its inherited project labels refer to front positions. The A body moves to the rear left and B moves to the rear right. The two red pad STLs are spares.

## Check a short section first

Print the [35 mm left grille section](Fit%20coupon%20-%20left%20grille.stl), [matching mesh sample](Fit%20coupon%20-%20mesh.stl) and one [left end clamp](Left%20end%20clamp%20x2.stl). Fit one actual fan corner pair. The blind pockets use a 4.6 mm pilot, a 5.3 mm entry and a 5.15 mm depth. Check insert fit in your material, the clamp pins in the fan holes, mesh flatness and actual screw engagement. The CAD leaves 0.15 mm between the tube ends and the screen for clamp take-up.

## Side assembly

![Exploded view of the right hand side with the clamps highlighted in red](Fan%20assembly.png)

The exploded view highlights the clamps in red, the mesh in blue-gray and the two right-hand spacers in light gray. All three print in black.

1. Work with each skirt off the frame. Fit eight inserts flush from the inside. Keep the outside honeycomb clean.
2. Fit the long screen over the eight holes. Start a short M3 × 5 at each end. The six central holes share the clamp fasteners.
3. Keep the fans in their original orientations. The left fans sit against the mesh. Each right fan needs one 1 mm spacer frame between the mesh and housing. The right project includes both. Keep the cable exits clear.
4. Place the double clamp between the two fans. Rotate the two identical end clamps so the arms point toward the fans. Each locating pin engages a fan mounting hole. Keep the left and right clamp sets separate. The right tubes are 1 mm longer.
5. Fit two M3 × 30 screws per clamp from the electronics side. Tighten evenly and check that each rotor turns freely. The nominal screw penetration into the skirt is 4.2 mm on the left and 3.2 mm on the right. The mesh is part of this thickness. If removed for cleaning, refit before using the clamps.
6. Confirm cable clearance, cooling and electronics temperatures on the built machine. The mesh uses 0.75 mm webs on a 6.25 mm pitch. The repeating pattern alone has about 77% open area. Borders, solid mounting areas and the main grille reduce that opening further.

## Rear assembly

![Matched joint](Rear%20corner.png)

Retain the original inlet, switch, rear wiring, underside hardware and rubber feet. The existing red pad pattern is unchanged. Replace the black rear corner bodies with the matched A/B pair and install the revised rear skirt. The replacement interfaces are confined to the ends. Both short screens measure 62.5 × 60 × 0.8 mm. Center one on the inside of each open vent group and secure only the solid margins. Leave the power hardware and cable paths unobstructed.

## What was checked

The focused Onshape test covered the skirt group, deck, four fan housings and rotors, two right spacers and 16 inboard fasteners. It reported no interference. A broader check reached Onshape’s result limit and flagged existing overlaps in the electronics and at the rear insert hardware. The stock right rubber foot also has a small modeled contact with its seat. No change was made to the ports or wiring. The right blade sweep has 1 mm nominal axial clearance to the screen. The insert geometry is represented by pilot pockets. Physical fit, insert retention, cooling, vibration and noise remain untested.

The four new projects contain the geometry and settings checked in Bambu Studio 02.09.02.65. The slicer completed but logged T65535 in its final AMS unload. Re-slice with your installed H2S profile and review that sequence. No machine G-code is included. The STEP is a locally rebuilt set of 19 valid printed solids in assembly position. The grilles and clamps use the live Onshape STL exports in print orientation. The front is unchanged and is supplied in its existing package.

For editing, use the concealed mounts, matching rear corners and vent screens in 51 together with the side fan hardware in 53. Their source is [51A]({url}ff88cafab2f14e5bfd1e9485). The original printed subassemblies in Corner_A:2 and Corner_B:3 are suppressed. Their hardware remains active.

Adapted from the project’s Voron Trident R2 models. See the included Voron license.
'''
(p/'Read me.md').write_text(s)
for link in re.findall(r'\]\(([^)]+)\)',s):
 if not link.startswith('https://'):assert (p/unquote(link)).is_file(),link
for f in p.glob('*.stl'):
 a=tr.load(f)
 assert a.is_volume and abs(a.bounds[0,2])<.001,f
assert len(list(p.glob('*.3mf')))==5
assert Path('revstep.log').read_text().startswith('19 []')
with zipfile.ZipFile('matched.zip','w',zipfile.ZIP_DEFLATED,compresslevel=5) as z:
 for f in sorted(p.iterdir()):z.write(f,'Matched skirts/'+f.name)
for f in p.iterdir():shutil.copyfile(f,out/f.name)
name=root/'R2 matched skirts - H2S.zip'
os.replace('matched.zip',name)
with zipfile.ZipFile(name) as z:
 assert z.testzip() is None
 for f in p.iterdir():assert z.read('Matched skirts/'+f.name)==(out/f.name).read_bytes()
 print('Verified',name,len(z.namelist()),name.stat().st_size)
idx=root/'Read me.md'
txt=idx.read_text()
a=txt.index('## Flat side skirts')
b=txt.index('## Change the print colors',a)
txt=txt[:a]+'''## Matched rear corners and concealed fan mounts

[Current print and fitting notes](Matched%20skirts/Read%20me.md) · [H2S projects, STLs and STEP](R2%20matched%20skirts%20-%20H2S.zip)

Keep the curved front. The revised side and rear skirts use inside clamps, black vent screens and the front corner geometry rotated 180°. Use 51 and 53 together. The earlier [flush-pad version](Flat%20side%20skirts/Read%20me.md) remains available as a historical reference.

'''+txt[b:]
idx.write_text(txt)
