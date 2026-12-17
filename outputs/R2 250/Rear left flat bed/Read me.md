# Trident R2 250 • rear-left reach at 0° tilt

[Corner view](Corner%20check.png) · [Both approaches](Both%20approaches.png) · [Approach from both directions](Flat%20bed%20corner.mp4) · [STEP pose](44%20Rear%20left%20-%20level%20bed.step)

**The head reaches X 0, Y 250 in plan. The flat sheet remains 7.95 mm below the nozzle.** The saved study shows the head at the full corner after travelling along the left side. The printed area is the nominal 250 × 250 mm square. The three service lines, gantry, SHT36 wiring, clips and bed were checked in their corresponding positions.

[Open the inspection tab in Trident Main](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/92fa833e06d2f3b94727b632)

## XY and the actual sheet

The toolhead was registered by the nozzle axis. The 254 mm plate has 2 mm of extra width on each side of the 250 mm print area. The nominal rear-left corner projects onto the sheet 2 mm in from its left and rear edge lines, 1.17 mm from the 4 mm radius corner. The closest point on the rounded edge is a further 0.83 mm left and 0.83 mm back. Both approaches also produced a fit at that point. This extra point is outside the nominal printing range and was only a CAD check. The sharp corner of the underlying metal plate is outside the rounded print sheet.

## Level-bed height

The [bed controller](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/a3388d47fb15f094ac6f5193) limits centre lift to +65 mm. The [T-frame placement](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/e7108e94a08d22af26c5d24e) raises the sheet by 15.9 mm over the original lift. At 0° tilt, all three supports rise together.

| CAD measurement | mm |
|---|---:|
| Nozzle tip in printer coordinates | −205.4488 |
| Top of the level spring sheet at centre lift zero | −278.4000 |
| Top of sheet at +65 mm | −213.4000 |
| Minimum nozzle-to-sheet distance at +65 mm | 7.9512 |
| Additional relative travel required for an example 0.20 mm gap | 7.7512 |

The 0.20 mm gap is an illustration. Confirm the bed and hotend mounting heights against the physical build before changing any offsets or stroke. No limit was overridden. The rigid head check excludes the cosmetic extruded strand below the hotend.

## Service loop

All three nominal lengths were preserved. The ribbed hose has 496.37 mm between its boot and rear datum plus the fixed riser and 9 mm inside the boot. The black lead has 516.47 mm free and the PTFE has 480.22 mm from the collet seat to the inner datum. Total modeled lengths are 706.55, 839.65 and 910 mm respectively. The electrical length ends at the modeled handoff.

| Approach | PTFE clearance at X 0, Y 250 | Tightest PTFE to upper-left rail on approach | CPAP bend radius at corner |
|---|---:|---:|---:|
| From the front along X 0 | 0.46 mm | 0.44 mm at Y 245 | 39.3 mm |
| From the right along Y 250 | 0.16 mm | 0.10 mm at X 47.5 | 39.3 mm |

The right-hand approach is sensitive to loop shape. Do not shorten the lines on these results. Keep the PTFE free in the guides. The earlier fold on the nearby Y 225–235 passes remains a concern. The close pass at Y 250 is a separate result. Check the route cold with the bed independently supported. Stop if the tube drags or a clip lifts.

The two main paths used 1.25 mm position increments, plus a separate right-hand approach starting at X 100. The CSV files use mm. The video and tables use sampled meshes. The table above uses the solid rail and a refined nearest point along the 4 mm tube. Larger clearances in the CSV are capped at 7 mm for lines, 4 mm for clip-to-hardware checks and 6 mm for clip-to-adjacent-line checks. The existing open magnetic supports, bends, clip friction, spring forces, heat, belts, manufacturing tolerances and real travel require physical validation. The sample positions are not machine instructions.

## What the CAD represents

The independent inspection STEP contains 205 solids. It uses the V32 hose, wiring and toolhead layout with the level T-frame reference. The CPAP is represented at its outer rib diameter. The inspection copy uses simplified fit shapes for the small fan housing, Bambu hotend and Nebula motor. The hotend tip and collet seat preserve their measured locations. The supplier originals were used for the local collision checks and renders. The two supplier parts raised translation faults in Onshape, so use the original Part Studio 31 for their fine details. Selected hardware, internal wiring, lower electronics and cosmetic parts are left out for visibility. The comparison renders use the ribbed hose and hide foreground frame members. The printer assembly in tab 00 and its saved tilt were left unchanged.
