# Y120 · Trident R2 250 bed prototype

[5M adjustable lift](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/60626f0037dd2e28a6c607a7) · [5L open frame](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/e6b64dd68110701ba79e152c) · [5N pose logic](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/6f0988147118db39990aaa8d)

5M in Main is set to 20° downhill at 5° from +X. Edit the final Y 120 tilt feature for tilt, heading and centre lift. The local STEP is level, with the 249 bodies used by 5N. Open Y120 viewer.html in a WebGL browser to orbit the assembly, switch views or try the tilt and heading sliders. Positive Z moves up. Both earlier Y-frame and full printer studies are retained independently. The older wired 5H view uses the original clamp.

## Assembly dimensions

The bed, all three mounting points, fork pin centres, Z rail contacts and T8 locations stay in their original level positions. Only the virtual intersection moves, 15.718 mm toward the front. Fit the new left and right printed forks as a pair. Each pin axis is turned 5.311° to align with its front rail. Keep the rear fork, pivot hardware, 24 mm standoffs and three MGN12C guides.

Use the A3 layout at 100% after checking the ruler. Align the rear arm vertically on the drawing. The front arms run 30° to the front edge. Verify 240 mm between the front holes and 205 mm from that line to the rear hole. The three square-cut aluminium profiles are 150 mm long. Leave the triangular opening. The three inner ends do not all lie the same distance from the junction.

| From each outer square end, mm | Front pair | Rear |
|---|---:|---:|
| Bed screw | 22.95 | 20.00 |
| Near edge of 100 mm guide | 9.45 | 16.00 |
| First rail screw, 25 mm pitch | 21.95 | 28.50 |
| Rail stop screws | 5.05 and 113.85 | 11.60 and 120.40 |
| Nominal side screw position | 107.74 | 101.94 |
| Inner square end to virtual intersection | 11.51 | 5.72 |

Seat one M5 nut in each side slot for the joint. Add the guide, cap and bed nuts before fitting the end hardware. Orient the long ends of the offset cap nuts toward the rail, and the outermost rail nuts toward the middle of the rail. Use the original rear stay and terminal bar locations. Check the template before tightening the six side screws progressively. Ensure the actual screws clamp without bottoming and the bed has room for thermal expansion.

## Confirm the brackets before ordering a batch

The [AliExpress drawing](https://www.aliexpress.com/item/1005013573516714.html) for 2020 - 120 (2pcs) is interpreted as 60 mm per leg, a 15 mm wide mounting face, 5.8 mm wall and Ø5.5 mm holes 12 mm from the ends. Two packs would provide one spare. The web, bend details and tolerances are approximations. Measure the physical sample. Free slots permit some hole-position variation. The gold colour identifies the three brackets in CAD.

## Verification scope

The STEP checks returned 102 solids in 5L and 249 in 5M. Checks/End stop travel.csv contains three rows per pose at zero centre lift over tilt angles 0 to 30° and headings in 1° steps. All 10,801 sampled poses cleared the selected mesh pairs. The smallest ideal stop margin is 4.282 mm. The bracket-to-cap clearance is a different measurement, about 2.8 mm at the closest points. A Ø4 mm straight driver envelope reached all six fasteners in the level model.

The arms rely on clamping friction. The old hub simulation does not establish stiffness or capacity for this design. Verify bracket seating, pin swivel, heat cycling, slip and bed deflection on a supported prototype. Check cable slack, print and nozzle clearance and full machine travel separately before powered operation. Source scripts use the earlier project sources and local caches. The STEP files and HTML viewer are self-contained.
