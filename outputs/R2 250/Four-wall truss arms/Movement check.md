# Four-wall lift · Main assembly check

[Open the printer](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/e1fc7d536dc0dd2fdafa8b66) · [Saved V12 printer](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/v/f9a7835c06d2e13505daf728/e/e1fc7d536dc0dd2fdafa8b66) · [Adjust the lift](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/2f66a79cf1aec021b9964c3c) · [Inspect the movement](Bed%20travel.html)

**The arms clear the tested carriage stroke. The upper bed corners can still reach the gantry.** Main is saved at 15° toward 330° with zero centre lift. The saved pose cleared the tested hardware. The Onshape bed feature now warns if the top sheet reaches the parked X beam envelope. It keeps all three controls and their original travel limits. It cannot limit a physical printer.

## What changed

The existing 109-body lift import now uses the approved four-wall arms, six Ø3 × 70 mm guides, the repositioned 80 mm magnets and three short caps. The 16 bed parts and three groups of 31 carriage parts still move together. Main and accent colors remain connected to the shared print color controls.

The original SHT36 lead crossed the rear arm at level, and the original keeper intersected it lower down. The new [rear cable clip](H2S%20-%20rear%20cable%20clip.3mf) moves the fixed cable centre from X −174 to −165.5 mm at Y 364 mm. Its pad remains centred at X −174, Z −427 on the front of the Eco bracket. The pad footprint is unchanged. The nominal fixed drop joins the straight section at Z −402 and ends at Z −483. The upper moving loop and CPAP hose are unchanged. Route the cable in the offset cradle. This print replaces the original straight rear loom clip only.

## Results

| Check | Result |
|---|---|
| Saved pose | Front left +15.90, front right −37.90 and rear +15.53 mm relative to level |
| Carriage sweep | Each station from −110 through +90 mm. No remaining modeled obstruction of the holders, caps, blocks or nuts in the tested travel |
| Rerouted rear cable and clip | 7.52 mm to the cable and 4.35 mm to the cradle at their closest sampled points. The pad remains fully supported |
| Side blower ducts | The closest front holder gap is only **1.10 mm** at +90 mm station travel. Check both sides in the actual build |
| Lift internals | 2.80 mm minimum sampled post gap and 11.49 mm to the plate stack. Intended ball-to-magnet gap 0.25 mm |
| Tilt and heading | 10,801 orientations, consisting of level plus 1–30° in 1° steps and a full 360° in 1° steps. The controller bounds correspond to 1,274,545 whole-millimetre lift combinations on that grid |
| Parked gantry | 58 orientations reach the X extrusion before the top of the permitted carriage travel. All occur at 27–30°, with headings near 210° or 330° |
| XY check | At the saved tilt and lift, all 121 tested positions cleared the rigid head and translated X bridge. At the same tilt and +65 mm lift, 15 of 121 positions intersected the toolhead |

At **30° toward 330°**, the slider and individual carriage limits alone allow about +59.29 mm centre lift. The conservative X-beam box warning begins near +55.05 mm. Mesh contact was found around **+55.28 mm**. I verified the Onshape preview at +54 mm and saw the warning at +58 mm, then restored the original pose. These values describe geometric contact with the parked bridge only. They are not operating targets. Toolhead location changes clearance.

## Evidence and limitations

[Full orientation grid](Bed%20travel.csv) · [Beam contacts](High%20corner%20contacts.csv) · [Rear clearances](Rear%20clearance.csv) · [XY checks](XY%20checks.csv)

The check used an Onshape Main export with the integrated CPAP toolhead and revised truss holders. All 109 moving body bounding boxes matched the 15° installation model within 0.01 mm. I replaced the two affected route meshes with fresh exports of the installed [42 cable and clip](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/5c9652d234696e826236ec14) and repeated the local clearance check. The rear drop and clip sweep used 801 points at 0.25 mm intervals. Distances are mesh estimates.

The plate-to-carriage tests used all 10,801 poses. Relative clearances are invariant to a common vertical shift. For the stationary model I checked individual Z groups by adaptive vertical subdivision and screened each oriented plate over the continuous allowable height interval with bounds, separating planes and swept boxes. Potential X extrusion contacts were checked against triangles, with first-contact heights refined by bisection. Normal guide-block-to-rail and nut-to-screw engagement were excluded. The warning uses the parked beam's Y band of 201–221 mm and lower face at Z −170 mm. The actual rounded corners give a little more room.

The separate XY grid translated the rigid carriage and bridge in 25 mm steps across a nominal 250 × 250 mm square at ten bed poses. The filament reference was excluded. This screen does not solve every combined XY path, moving cables, belt motion, flexible hose shape, manufacturing tolerance, temperature, forces, magnetic retention or a printed object. The physical machine was not operated. Keep the bed independently supported for cold checks. The open ball seats still require retention and physical validation before powered travel.
