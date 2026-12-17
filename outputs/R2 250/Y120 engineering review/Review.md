# Y120 bed engineering review
17 December 2026 · Trident R2 250 · [Current design, 5M](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/60626f0037dd2e28a6c607a7) · [Previous design, 5B](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/c8aeb0b5a82be3805103456d)

**Decision** — Build one Y120 trial if sourcing simplicity and useful tilt range are the priorities. Keep the side clamp as the stiffness reference. The brackets lose the positive alignment of the machined channels. The previous Onshape hub stress results apply only to their own fixture. No result below qualifies a payload, heated print or firmware setting. Onshape Main is unchanged.

## 1   Motion and reach

The 249-body CAD and the motion model use the same three pin centres. Each nominal radial guide slides, its carrier rolls around the shaft, and the rod end absorbs the remaining angular error. The virtual intersection is 15.718 mm forward of plate centre. The surface is 79.6 mm above the level pin plane. The centre lift control is relative to the joint geometry. It cannot hold a point on the surface stationary by itself.

| At 30° over 360 headings | Side clamp | Y120 |
|---|---:|---:|
| Minimum carriage-to-stop margin | 1.85 mm | 4.28 mm |
| Peak absolute Z travel at zero lift | 84.90 mm | 80.00 mm |
| Maximum transverse rod-end angle | 3.90° | 4.06° |
| Maximum lateral displacement of surface centre | 51.19 mm | 51.19 mm |
| Total moving mass estimate | 3.81 kg | 3.72 kg |

The extra travel comes from the changed rail geometry. An equally positioned rigid hub could use the same geometry. At 30° the front sliders use up to 31.22 mm outward and 9.79 mm inward. The rear uses 28.62 and 10.72 mm respectively. The rear inward limit governs. Keep the 100 mm guides and short carriages.

| Tilt | Centre lift available in every sampled direction | Maximum XY shift of top centre | Largest centred square* | Minimum stop margin |
|---|---:|---:|---:|---:|
| 0° | −110 to +90 mm | 0 | 250 mm | 15.00 mm |
| 10° | −85.57 to +65.57 mm | 15.11 mm | 223 mm | 13.93 mm |
| 15° | −72.87 to +52.87 mm | 23.50 mm | 210 mm | 12.56 mm |
| 20° | −59.57 to +39.57 mm | 32.35 mm | 196 mm | 10.55 mm |
| 25° | −45.39 to +25.39 mm | 41.60 mm | 182 mm | 7.84 mm |
| 30° | −30 to +10 mm | 51.19 mm | 168 mm | 4.28 mm |

*Approximate projection only. Assume a fixed 250 × 250 mm nozzle workspace centred on the level bed and a bed-aligned square at the surface. At each angle take the smallest reachable centred square over headings sampled every 1°. Actual XY overtravel, part height, nozzle shape and motion limits change these values. A 200 mm tall box at 30° is a load case only.

**Control implications.** Apply the full bed-to-machine transform to each toolpath point. Include translation, height and the small extra rotation about the bed normal (up to 0.239° at 30°). At 30° the top centre can drop 19.91 mm at zero commanded lift. At that angle changing tilt by 1°/s can require 3.22 mm/s of Z speed, and changing heading by 1°/s can require 1.40 mm/s. These are separate local derivatives. Combine the rates with lift, then check speed and acceleration for each drive. Verify with external metrology. The offline viewer does not implement printer control.

The existing frame test sampled 2,173 poses. 1,839 passed the modelled travel and plate-plane constraints without additional reported mesh contacts. 334 exceeded those constraints. The repeated guide and nut interfaces were filtered. The gantry was parked and the toolhead, moving cable, print and hot distortion were excluded. Check actual usable screw engagement, carriage support at the ends and the full cable path at extreme lifts.

## 2   Load and compliance

CAD volume estimates give 3.120 kg carried and 0.601 kg on the translating Z assemblies, including an estimated 0.088 kg for all three brackets within the carried mass. Printed parts use solid volume at 1.07 g/cm³. Other assumed densities and part volumes appear in Analysis/bodies.csv. Weigh the real assembly to refine the model.

Gravity equilibrium used three force components per support, net force and moment balance, and free sliding along each axis, including the gravity component of each moving eye and carriage. No driving acceleration, joint friction, thermal preload, compliance or cable drag is included. Extrema can occur at different headings.

| Case at 30° | Largest front resultant | Largest rear resultant | Smallest vertical reaction |
|---|---:|---:|---:|
| Empty | 13.5 N | 18.0 N | +2.4 N |
| Centred 394 g part | 15.4 N | 20.5 N | +2.2 N |
| 1 kg at X −92, Y −92 mm, CG 95 mm above plate | 23.4 N | 21.0 N | +0.12 N |
| 4.39 kg full-box example | 37.0 N | 47.9 N | −4.4 N |
| 15.875 kg solid mathematical bound | 103.4 N | 133.8 N | −22.3 N |

The large example assumes a centred 250 × 250 × 200 mm PETG box, 1.27 g/cm³, 1.6 mm walls, two 1 mm skins and 25% interior fill. At 20° its minimum vertical reaction is +2.47 N and at 25° it is −1.29 N. A negative value means the connection must react tension. It does not by itself prove loss of contact. Check backlash on direction reversal, captive retention and whether the drives hold position.

## 3   Rear fork trial

![Rear fork with experimental offset rib highlighted](Views/rearShort.png)

The first 12 mm rib collided with the rear motor cover at −109 and −110 mm of rear carriage travel. Reject that geometry. The revised trial rib extends 7 mm below the original base and is 18 mm wide. Moving it 2.5 mm away from the tie increases the local modelled gap from 0.08 to 2.58 mm. The added volume corresponds to approximately 6.5 g at the assumed solid density. Use only the 7 mm trial (rearShort) for comparison. The source STEP uses the fork pin as its local origin.

| Local 100 N vertical test | Peak movement, 2.1 mm mesh | Peak movement, 1.55 mm mesh |
|---|---:|---:|
| Previous front | 0.194 mm | 0.198 mm |
| Y120 front | 0.192 mm | 0.195 mm |
| Existing rear | — | 0.438 mm |
| 7 mm offset rib trial | 0.397 mm | 0.399 mm |

The local linear tetrahedral test applies 50 N on each lower pin-bore half, fixes the flange seat vertically and guide pad horizontally. E = 1.6 GPa, Poisson ratio 0.36. The rear baseline reuses the same unchanged rear fork test. The front change is within mesh sensitivity. The offset rib reduces rear peak displacement by about 9%. The 7 mm addition cleared the moving assembly in 10,801 zero-lift poses and the fixed reference meshes at 0.25 mm rear travel increments. Clearance to the rear motor cover drops from 11 to 4 mm at −110 mm. The moving cable and electronics bay are outside this test. Do not equate these figures with nozzle error or a hot printed-part strength rating. Test a smooth root blend, print orientation and creep before adopting the rib. The bearing seat near the T8 flange remains a stress concentration. The experimental file is separate from the current design.

## 4   Parts and tolerances

- **Roll shaft and bushes.** The CAD Ø7.95 shaft inside an Ø8.02 bore gives 0.07 mm diametral clearance. With opposed contact over a 23.9 mm effective span and 42.5 mm offset, a rigid-body rocking estimate gives about 0.25 mm peak-to-peak free motion at the eye. The Ø6 pin also crosses Ø6.24 printed bores in CAD, so preserving the grip across the eye stack matters. This is a sensitivity example, not measured backlash. The 25 mm shoulder minus 23.9 mm housing and two 0.5 mm shims gives only 0.10 mm nominal axial float. A [Ganter ISO 7379](https://live-katalog.ganternorm.com/pdf/ganter/en/7379.pdf?dispositiontype=attachment) length tolerance of +0.25 mm alone could take that to 0.35 mm. Measure every pair after pressing, shim individually and check free rotation cold and hot.
- **Standard alternatives.** [SKF PCM 081010 E](https://www.tme.com/Document/2fa2001ac621381ec819f1c90c1b1304/204.pdf) is an 8 × 10 × 10 PTFE composite sleeve. [SKF shaft guidance](https://cdn.skfmediahub.skf.com/api/public/0901d19680090e01/pdf_preview_medium/0901d19680090e01_pdf_preview_medium.pdf#page=23) and the [MISUMI h7 low-head shoulder screw](https://th.misumi-ec.com/th/pdf/fa/2014/p2_217_002.pdf) make a useful pair to evaluate. For Ø8 × 25, verify M6 thread length, finish, hardness and fitted clearance. The Ø6 low-head family has a different thread, so retain the Ø6/M5 cross pin. [IKO PHS 6 EC](https://help.bdsbearing.com/hubfs/Knowledge%20Base/IKO/IKO%20Dimension%20and%20Interchange%20Table%20Catalog.pdf#page=129) matches the main nominal rod-end envelope. Check swivel and usable thread depth on the actual part. The 13 mm fork slot has exactly 9 + 2 + 2 mm of nominal stack. Select spacers by actual measurement.
- **Carrier.** Keep the three identical machined carriers. A [MISUMI JFBA8](https://us.misumi-ec.com/pdf/fa/2019_US_0464.pdf) has a 16 mm axis height versus our 14 mm, a different mounting interface and a different axial stack. It needs a redesign. The [HIWIN MGN12C reference](https://www.hiwin.cz/media/downloadcatalog/HIWIN-CATALOGUE-LINEAR-GUIDEWAYS.PDF#page=133) lists 13.7 N·m for its lower static moment axes. The 4.39 kg example gives a 42.5 mm lever estimate of 2.03 N·m at the pin. Account for the vertical offset, dynamic loads and real guide data separately. The generic guide has no established equivalent rating.
- **Heat.** With [typical aluminium expansion](https://amesweb.info/Materials/Thermal_Expansion_Coefficient_of_Aluminum.aspx) of 23.4 µm/m·K and 60 K plate-to-frame temperature difference, 240 mm grows about 0.34 mm relative to the frame. The Ø3.4 holes only give about 0.20 mm radial clearance to nominal M3 screws. Friction can prevent sliding altogether. Consider one datum, one radial slot and one floating support with positive vertical retention. Check the real counterbores and heater before changing the plate.

## 5   Prove it on one assembly

1. Inspect shoulder lengths, installed bore sizes, articulation and end float. The CAD requires about 4.07° transverse articulation and 30° shaft roll. Measure play under reversing load at the eye with a dial indicator.
2. Fixture the three arms at the mounting triangle. Scribe witness marks across bracket and profile. Apply repeatable loads in both directions and measure centre displacement, relative twist and permanent shift against the previous side clamp. Repeat after heating. The single side bolt at each end of each bracket makes slip a priority.
3. Measure the rear pin relative to the stationary guide and bed surface separately. Compare the original rear fork and the rib, then repeat at operating temperature with a sustained load. For a 0.2 mm layer, 0.05 mm repeatability is a suggested initial project target, not an achieved specification.
4. Before printing, qualify the installed toolhead, plate, cable loop and actual part envelope at low tilt. Compare commanded and measured nozzle-to-surface positions at the centre and corners. Increase the envelope only as the tests justify it.

The analysis files and code are included for traceability. Rebuilding them depends on this project’s CAD caches and earlier Y-frame sources. The report and the rib trial STEP are self-contained.
