from pathlib import Path
import shutil,json,zipfile,re
from urllib.parse import unquote
out=Path('../../outputs/R2 250/Curved front')
(out/'Read me.md').write_text('''# Trident R2 250 · Curved front

[Printer in Main](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/e1fc7d536dc0dd2fdafa8b66) · [51 Honeycomb skirts](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/372e940e246e6f68dff38405) · [Assembly STEP](R2%20curved%20front%20-%20five%20parts.step)

![Curved front and 35° display](Installed.png)

## Parts to print

Replace the front skirt and both black front corner bodies. Reuse the two existing red pads, rubber feet and hardware. The extra pad STLs are spares. Left and right are as viewed from the front of the printer.

| Bambu Studio project | Contents | Estimated time | Estimated material |
| --- | --- | ---: | ---: |
| [Front](H2S%20-%20curved%20front.3mf) | One carrier, black with red line | 12 h 26 min | 293 g |
| [Corners](H2S%20-%20black%20corners.3mf) | B left and A right, black | 2 h 42 min | 66 g |

Both plates use the H2S 0.4 mm nozzle, ASA, 0.20 mm layers, four walls, 22% gyroid, 6 mm brim and automatic build-plate-only supports. The front is angled on the plate and measures about 274 × 256 × 76 mm in print orientation. The projects use slot 1 for black and slot 3 for red. Confirm spool mapping and review support access in the USB passage and counterbores. The [single-color STL](Front%20-%20one%20color.stl) uses the same orientation.

The slicer returned success for both plates. Its command-line log flagged T65535 in the machine end sequence. Re-slice with the installed H2S profile and check the unload sequence before printing. These are editable projects with no machine G-code included.

## Fit first

1. Try the [left section](Fit%20sample%20-%20left%20corner%20and%20USB%20guide.stl) with the B corner. The modeled gap at the tightest point is 0.20 mm. Check the printed joint and remove support material before fitting the display.
2. Fit the black corner bodies to the frame before the grille. The corner M3 frame screws sit 168 mm either side of centre. Access them through the open side with the short leg of a hex key. A straight approach from underneath is blocked by the pad seat. The original M5 insert and the three M3 pad pilots per foot are unchanged.
3. Before attaching the front, confirm the sliding frame nuts are at ±86 mm and ±147 mm from the printer centre. Check the openings with the driver. The display keeps its 103.7 × 51 mm fastener pattern and 35° angle.
4. Route all four USB leads through the guard before fastening the screen. Feed the smaller connector ends first as needed. Rest the plug bodies on the saddle and guide the jackets over the middle support into the four 6 mm lanes. Fit one tie at the saddle and one at the outlet through the paired slots, using ties up to 3.6 mm wide. Keep the locks clear of the board and avoid compressing the jackets.
5. Continue to the electronics deck tie points. The modeled leads stop at the end of the tray. Check the actual plug bodies, strain reliefs, minimum bend radii and underside closure before use.

![USB tray seen from inside the printer](USB%20guide.png)

The [transparent view](USB%20paths.png) uses different colors to identify the four 5 mm jacket paths. The finished front hides these runs behind the honeycomb.

## Checks and editing

Onshape reported no interference in separate checks of the seven printed parts at the front, the carrier with the chassis, display and deck, and the carrier with the display, deck and equipment. At each foot, the modeled M5 insert and three M3 pad screws overlap their original undersized holes. The revised frame keys and M3 frame screws cleared. Wider checks also flagged existing contacts outside this redesign involving the rear corner, power supplies, frame hardware and electronics. These remain unresolved. Fit and retention have not been physically tested.

In 51, edit **R2 curved front and corners** for the display accent and its length. Use [01 Colors](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/fd1bffedce414be02abb6686) for mainRGB, accentRGB and swapColors. [51A](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/ff88cafab2f14e5bfd1e9485) applies the clearances, colors and accent to [51B](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/65c2e02e07e8b306e1d3f2ce). The curved base and tray in 51B are imported solids. Add further direct edits there. Tab 52 retains the inset display and four jacket models.

The previous front is saved as **V3 - Slim front and original R2 feet**. For a complete rollback, branch from V3. The legacy option in 51A alone leaves the original printed groups suppressed in Corner_A:1 and Corner_B:1.

The five-part STEP combines the four Onshape corner and pad solids with the corresponding locally generated carrier because the raw Onshape STEP carrier failed local validation. The repacked file reopens as five valid solids. The single-color STLs use the Onshape exports, oriented for printing. A tiny missing triangle in the left corner export was closed before checking that all print meshes are watertight. The two-color project retains separate main and accent volumes.

Adapted from the project's Voron Trident R2 models. See the included Voron license.
''')
shutil.copyfile(out.parent/'Source/Voron LICENSE',out/'Voron LICENSE')
fp=out.parent/'R2 curved front - H2S.zip'
for s in re.findall(r'\]\(([^)]+)\)',(out/'Read me.md').read_text()):
 if not s.startswith('https://'):assert (out/unquote(s)).is_file(),s
with zipfile.ZipFile(fp,'w',zipfile.ZIP_DEFLATED,compresslevel=5) as z:
 for f in sorted(out.glob('*')):
  if f.is_file():z.write(f,'R2 curved front/'+f.name)
with zipfile.ZipFile(fp) as z:
 print('zip',len(z.namelist()),z.testzip(),fp.stat().st_size)
