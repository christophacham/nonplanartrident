# DownDraft 4010 · V20 installed hotends

[All 15 heads in Onshape](https://cad.onshape.com/documents/6e6c3492d7efc0a26e855068/v/a5554ecd986d62ca05975c0a/e/942c6044dccaa89f9f41d432) · [Drawing](https://cad.onshape.com/documents/6e6c3492d7efc0a26e855068/v/a5554ecd986d62ca05975c0a/e/d190a46fa62eb16d2ff8eb7a) · [Browser preview](https://cad.onshape.com/documents/6e6c3492d7efc0a26e855068/v/a5554ecd986d62ca05975c0a/e/cd792ac2e54d9086e3181d0b) · [Editable workspace](https://cad.onshape.com/documents/6e6c3492d7efc0a26e855068/w/73e89922fc56e5405adcfe67/e/942c6044dccaa89f9f41d432) · [Earlier V19 comparison](https://cad.onshape.com/documents/6e6c3492d7efc0a26e855068/v/7210323b74c25c9d6e0d690d/e/2841e0ff091a1883019e26ca)

**Keep the Bambu at its current position.** The three Ø3.2 mm holes line up with the axes of the rear inserts within 0.001 mm in CAD. The rear contact faces are at Y 15.4101 and 15.4100 mm. The tip falls 0.64 mm below the common datum. Raising the Bambu by that amount would move its mounting holes off the inserts. Measure the real nozzle and set the tool offset after assembly.

The V19 Dragon upper mount did have an interference. Its Ø4.50 mm hole overlapped the Ø4.77 mm Bambu locating lip by 0.135 mm radially. In the V20 comparison I added a Ø5.10 × 3.40 mm recess just at that end of the bore. The pilot now has roughly 0.165 mm radial and 0.35 mm axial space. The backplate and three inserts stay fixed. Check the printed recess and the actual pilot before fastening. These are model dimensions, and small registration differences at the seating faces are below 0.001 mm.

## Reading the layout

Select Front and zoom to fit. Read left to right in each row. The teal guides surround the installed nozzles. Expand any head to hide its Guide item. The rows correspond to the low, middle and high 2510 heatsink fan positions. The center heights in each head's own coordinates are 35.49, 41.49 and 55.49 mm. The assembly uses the same mounting reference in each position. The CSV includes both local and grid coordinates. Negative local Z means the nozzle sits lower.

| ID | Hotend | Upper mount | Fan | Tip Z (mm) | Installed angle | First contact | Min. duct gap (mm) |
|---|---|---|---|---:|---:|---|---:|
| 01 | Bambu | DRGN + pilot relief | Low | -0.64 | 20.15° | Hotend / sock | 1.42 |
| 02 | Dragon HF | DRGN | Low | 0.00 | 12.34° | Hotend / sock | 2.11 |
| 03 | Chube Compact | CHBC | Low | 0.00 | 15.90° | Hotend / sock | 1.43 |
| 04 | Revo Voron | REVO | Low | 0.00 | 21.67° | Front cover | 1.48 |
| 05 | TZ-V6 v2 | TZV6.2 | Low | 0.00 | 21.67° | Front cover | 3.23 |
| 06 | Dragon ACE | D.ACE | Middle | 0.00 | 21.67° | Front cover | 4.02 |
| 07 | Rapido HF | RAPID | Middle | 0.00 | 21.67° | Front cover | 2.17 |
| 08 | ReVolcano | R.VOL | Middle | 0.10 | 21.54° | Front cover | 5.38 |
| 09 | Tricorn Short | TRI.S | Middle | 0.00 | 17.47° | Hotend / sock | 3.27 |
| 10 | HeatCore Air | Blank + HC4 | Middle | 0.00 | 21.67° | Front cover | 2.58 |
| 11 | Dragon ACE + MZE | D.ACM | High | -0.40 | 22.21° | Front cover | 3.08 |
| 12 | Rapido UHF | D.UHF | High | 0.00 | 21.67° | Front cover | 2.72 |
| 13 | Rapido X | RAP X | High | -0.90 | 22.88° | Front cover | 2.92 |
| 14 | Goliath Air | GOLIATH | High | 0.00 | 21.67° | Front cover | 0.91 |
| 15 | Tricorn Long | TRI.L | High | 0.00 | 17.47° | Hotend / sock | 3.38 |

The source set has 13 dedicated mount shapes and one blank. This study uses one representative hotend per dedicated shape, a custom HeatCore Air adapter from the blank and our additional Bambu variant. Some mounts also accept other hotends. The high and middle front covers are V20 prototypes derived from the rounded V17 shell, with the fan and its opening raised by 20 and 6 mm. The wave mark sits below the fan on the high cover. The DD13 4010 part cooling ducts, blowers, Nebula and StealthChanger backplate stay in place.

**HeatCore Air** uses a 56.80 mm seat with the middle fan, putting the modeled tip on the nominal plane. The hole centers form an 11.314 mm square with Ø3 mm holes for M2.5 hardware and Ø5.5 mm recesses leaving 5 mm of material to the seat. This is a custom proposal. The Air model uses the common ALPS geometry with the probe parts omitted. Verify the plain Air stack and actual hole depth before sizing hardware. The installed limit is the lower cover at 21.67°, versus 31.34° for this hotend by itself.

## Fit checks before building

- **01 Bambu** · Existing rear mounting pattern. V20 adds clearance around the upper pilot only.
- **02 Dragon HF** · Heater faces forward. Check cable bends in this orientation.
- **03 Chube Compact** · Simplified integration model. Rear cartridge gap is only 0.41 mm.
- **04 Revo Voron** · Fused coldside and nozzle reference. Check exact nozzle and sock variant.
- **05 TZ-V6 v2** · V6 nozzle in the TZ-V6 v2 reference.
- **06 Dragon ACE** · Standard ACE, without extender.
- **07 Rapido HF** · First-generation HF. Open surfaces in source CAD. Route leads separately.
- **08 ReVolcano** · Revo Voron coldside, CHC-V heater and Volcano nozzle.
- **09 Tricorn Short** · Short air-cooled module. Sock limits the cone.
- **10 HeatCore Air** · Custom blank. Air estimate from ALPS body with probe hardware omitted. Confirm delivered hardware.
- **11 Dragon ACE + MZE** · ACE with separate MZE and V6 nozzle. Stock block sock only. Verify extender stack.
- **12 Rapido UHF** · First-generation UHF. Open surfaces in source CAD. The straight cable model conflicts with surrounding parts and needs rerouting.
- **13 Rapido X** · Source CAD has an invalid body. Verify the 62.70 mm stack against the 61.80 mm seat.
- **14 Goliath Air** · Stop before printing. Lead geometry overlaps the high fan frame by about 0.38 mm.
- **15 Tricorn Long** · Long air-cooled module. Sock limits the cone.

The chosen Goliath orientation has the smallest interference of the four cardinal orientations tested. About 0.184 mm³ of the modeled leads still intersects the fan. The zero rear gap on the Bambu indicates intended contact. The zero fan gap on the Goliath indicates the clash. The shared cover also has a small frame locating feature overlap of about 0.097 mm³ in all three fan positions, inherited from V17. The impeller did not intersect the cover in those checks. Test the fan pocket and fastener seating before a full print.

### What the rings mean

Each spoke starts at a 0.75 mm radius in the actual tip plane and ends at a radius of 38 mm. The guide represents the minimum sampled slope from horizontal over all directions. For each mesh vertex above the tip and outside the excluded radius, the angle is atan2(height above tip, radial distance minus 0.75 mm). The minimum across the assembled head determines the ring. The exclusion gives a common basis for comparison across different nozzle flats. A value like 20.15° describes the modeled geometry and has no built-in safety margin. The head angles are rounded for comparison. This calculation cannot establish a machine tilt limit.

The gaps are minimum mesh distances between the modeled hotend and each neighboring part. Missing leads, strain relief, sock variants, hotend tolerances, fastener lengths and thread engagement still need checking. Some comparison heads omit mounting screws. No validation of airflow, thermal performance, loaded motion, print collisions or bed travel is included. The same ducts sit 0.64 mm closer vertically to a nominal-height tip than to Bambu's tip.

In Onshape the assembly error filter points to the shared Nebula extruder on all 15 heads, Bambu component 01 and Rapido X component 01. These imported references are visible, but they have geometry faults. The error filter did not flag the new mounts or covers. Treat the hotend measurements as provisional, particularly on the affected models.

### Files

- The STEP is a positioned assembly with imported geometry. The local reimport contained 960 solid occurrences including guide and hardware geometry. The ducts use lightweight faceted geometry. The GLB has more detailed duct surfaces. The 15 rings were separately checked against each modeled tip.
- DD20 - Bambu fit.pdf shows the measured pilot sections and rear insert axes. The 15-head comparison PDF is a single A2 sheet. The side views hide the ducts to expose the seat. Overview.png is a smaller preview. The CSV records the 15 sets of positions, gaps and model notes in mm and degrees.
- Prototype parts contains the two new upper mounts and two revised wave covers as individual STEP files. Each reopened as one valid solid. These are for fit review and do not constitute a manufacturing release.

### CAD sources

The starting assembly was the project's V17/V19 DownDraft. The mounts and fan positions follow the [Voron CAD snapshot](https://github.com/VoronDesign/voron-downdraft/tree/1115c4d4385810d5888dcd6253a4f9667c77f058/CAD) and [hardware list](https://github.com/VoronDesign/voron-downdraft/blob/main/HARDWARE_COMPATIBILITY_LIST.md). Hotend geometry comes from [Phaetus Dragon HF](https://github.com/Phaetus/Dragon-HF/tree/b2a8a226539c826e9543f87b136d7d26afa7cccf/Product%20Model), [Rapido](https://github.com/Phaetus/Rapido/tree/ca025effebbf63a48dda88ec3a6039fd3c081f0a/Product%20Model), [Rapido X](https://github.com/Phaetus/Rapido-X), [Chube](https://www.chubehotends.com/integrations), [AntHead references](https://github.com/PrintersForAnts/AntHead/tree/main/CAD/Base_CAD_Files), [Trianglelab Dragon ACE](https://drive.google.com/drive/folders/1R1h9nurG1gcg_A4-32Vh6BCk-aoYUekb), [Tricorn](https://github.com/tricornhotend/tricornhotend.com), [Mellow HeatCore](https://github.com/Mellow-3D/HeatCore-4) and [VzBoT Goliath](https://github.com/VzBoT3D/Goliath).
