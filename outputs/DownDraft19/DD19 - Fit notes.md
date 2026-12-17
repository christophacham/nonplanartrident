# DownDraft 4010 · V19 installed clearance

[Four heads in Onshape](https://cad.onshape.com/documents/6e6c3492d7efc0a26e855068/v/7210323b74c25c9d6e0d690d/e/2841e0ff091a1883019e26ca) · [Drawing](https://cad.onshape.com/documents/6e6c3492d7efc0a26e855068/v/7210323b74c25c9d6e0d690d/e/9838b89bd3bc66661271f065) · [Editable workspace](https://cad.onshape.com/documents/6e6c3492d7efc0a26e855068/w/21129ced454ed11ffe550474/e/2841e0ff091a1883019e26ca) · [V17 reference](https://cad.onshape.com/documents/6e6c3492d7efc0a26e855068/v/de012b575803555447065c69/e/a7ff85bbf95e998897680908)

**Keep Bambu for now.** For more clearance, the Rapido UHF is the only one of these three swaps that beats the Bambu reference with the silicone sock installed. The assembled gain is about 1.5° on the common V17 front. A Rapido build would require its own cooling front and a wire route. Its generous clearance as a standalone hotend leaves room for further improvement if you subsequently change the lower cover.

### Individual Onshape assemblies

| Left to right | Mount | Tip Z (mm) | With sock | Bare | First contact with sock |
|---|---|---:|---:|---:|---|
| [01 Bambu V17](https://cad.onshape.com/documents/6e6c3492d7efc0a26e855068/v/7210323b74c25c9d6e0d690d/e/6d7214a22cd7320be6c661bd) | DRGN as modeled | −0.64 | 20.15° | 22.54° | Sock |
| [02 Phaetus Dragon HF](https://cad.onshape.com/documents/6e6c3492d7efc0a26e855068/v/7210323b74c25c9d6e0d690d/e/57b6e2661c75f736cf8a1b36) | DRGN | 0.00 | 12.34° | 16.29° | Sock extension |
| [03 Chube Compact](https://cad.onshape.com/documents/6e6c3492d7efc0a26e855068/v/7210323b74c25c9d6e0d690d/e/90f3a5d6a5e205572ccf7eb7) | CHBC | 0.00 | 15.90° | 21.45° | Sock perimeter |
| [04 Phaetus Rapido UHF, first generation](https://cad.onshape.com/documents/6e6c3492d7efc0a26e855068/v/7210323b74c25c9d6e0d690d/e/c29c3f8323f66467d0fc2ff4) | D.UHF | 0.00 | 21.68° | 21.68° | Lower front cover |

In the master assembly, use Front and Zoom to fit. The four heads share a mounting frame. Each teal clearance ring is centered on its installed nozzle. Hide **05 DD19 - Installed clearance rings** to turn off all guides, or expand the group to hide one at a time. The angles describe the complete toolhead with the sock fitted. The colored solids are visual guides, excluded from the mass and clearance calculations. The PDF is a static drawing with front, right, underside and tip views.
 
[V18 archive with separate hotends](https://cad.onshape.com/documents/6e6c3492d7efc0a26e855068/v/beb3fb8c2322a2b263dc1ef5/e/2841e0ff091a1883019e26ca)

### Guide positions

Each spoke centerline starts on a 0.75 mm radius in the plane of the installed tip and reaches a 38 mm radius ring. The 0.58 mm diameter stroke is for visibility. Guide Y is zero. Coordinates below are in mm in the master assembly.

| Head | Tip X | Tip Z | Ring center Z |
|---|---:|---:|---:|
| Bambu | −153.000 | −0.640 | 13.027 |
| Dragon HF | −50.964 | 0 | 8.151 |
| Chube Compact | 51 | 0 | 10.608 |
| Rapido UHF | 153 | 0 | 14.805 |

### What changed

The V17 rounded wave cover, V16 upper hardware, two M3×40 lower screws, 2510 fan in its low position, DD13 4010 ducts, blowers, cutter, Nebula and StealthChanger plate stay in place. The Bambu reference retains the three rear inserts. The other three heads use overhead fasteners and leave those pockets unoccupied. The original backplate clears the three rigid alternatives in the positions shown. There is no reason to cut it based on this check alone. All wiring and any cable strain relief still need a separate check.

- **Bambu.** The reference assembly already contains the DRGN upper part. Its nominal Ø4.50 central hole overlaps a Ø4.77 locating pilot by about 0.135 mm per side. The CAD intersection totals about 5.36 mm³. Verify the physical pilot, the bore and the seating face before relying on this stack. V18 preserves this discrepancy for comparison.
- **Dragon HF.** The forward-facing block clears the rear plate by 4.26 mm. In the opposite orientation the sock reaches 1.13 mm into the plate, about 30 mm³. A quarter turn either way hits a duct. The removable groove collar is excluded. The nominal nozzle center is about 0.036 mm off the heat sink axis in the supplied CAD. The V17 DRGN part is reused. Feed the heater and sensor wires clear of the front hardware.
- **Chube Compact.** Replace one printed shape with CHBC. The rear gap is only 0.41 mm to the modeled cartridge, before adding the harness. The manufacturer supplies a simplified integration envelope. The front edge of this envelope does not establish a thermal result. The 21.45° sock-off contact occurs at a lower screw.
- **Rapido UHF.** Replace the upper part with D.UHF. The V17 low fan center is at Z 35.49. Voron’s high front puts it at Z 55.49. The low fan is deliberately retained here for comparison. The supplied straight wire geometry hits the backplate in the chosen orientation, the fan when turned 180°, and the ducts when turned either 90°. Design a lead route or local relief and a high-fan front before a build. Recheck the cone with that front. The original Rapido UHF is distinct from Rapido 2.

### Geometric checks

The three alternate mounting patterns are centered on a square of side 11.314 mm. Each nominal screw center lies 5.657 mm from each centerline. The mount seat is 5.0 mm above the hotend face. The modeled 8 mm screws have 3 mm nominal projection. Dragon and Rapido use M2.5 clearance models. Chube uses M3. The shanks are smooth, with no modeled thread engagement. The modeled heads seat in their counterbores without solid overlap. The mount solids also show no measurable volume conflict with the plate, V17 cover, cutter carrier or extruder base in the nominal CAD positions. Confirm thread size, depth, tool access and wire clearance before buying hardware.

The DD13 outlets are fixed. The tip moves up 0.64 mm in all three alternate assemblies, reducing each outlet lip’s height above the tip by 0.64 mm. Body-to-duct and rear gaps in the CSV are minimum distances on the detailed display meshes with the sock fitted. The STEP contains lightweight faceted duct replicas. Use the project’s DD13 source files for their original detail.

The clearance check uses the V17 convention of measuring slope from horizontal outside a fixed radius of 0.75 mm around the nozzle center. For each mesh vertex above the tip at radial distance r > 0.75 mm, calculate atan2(height above tip, r − 0.75 mm) and take the smallest value over the head. This common exclusion ignores geometry immediately at the tip. It does not imply equal physical nozzle flats. The Rapido by itself reaches about 32.51° with its sock. Its complete head reaches the cover at 21.68°. Angles are rounded for comparing the models and do not set machine limits. Bed travel, protruding prints, deflection, thermal expansion, wire bends, airflow and dynamic motion have not been validated.

### Mass estimate

The common allowance is about 302 g. It includes 143 g for the [Nebula](https://github.com/bigtreetech/docs/blob/master/docs/Nebula.md), 74 g of shared printed parts using about 90 cm³ at an effective 0.82 g/cm³, 37 g for fasteners and small metal parts, an assumed 38 g for the three fans and 10 g for small remaining items. This is an estimate for the modeled assembly, excluding the external harness and any additional toolboard. An error of tens of grams is plausible.

| Hotend | Hotend allowance | Mount + fasteners | Approximate total |
|---|---:|---:|---:|
| Bambu | 35 g assumed | 18 g | 355 g |
| [Dragon HF](https://www.hotend.eu/p/phaetus-dragon-hotend-hf-oem-high-flow) | 47 g | 19 g | 370 g |
| [Chube Compact](https://www.chubehotends.com/) | 63 g | 20 g | 385 g |
| [Rapido UHF](https://manuals.plus/m/50b4a6fd20f7db2edfca1a3ce40c396935c0ab884d27654bc43d808b246c5a3f) | 54 g | 15 g | 370 g |

Vendor weights can include different accessories and lead lengths. Values are rounded to about 5 g. Compare actual weighed modules before making a motion-tuning decision.

### Files and limitations

- **00 DD19 - Installed hotends.step** contains the same positioned assemblies as Onshape. They are imported geometry without parametric mates. The comparison STEP reopened locally with 268 solid occurrences including the four guides. The Rapido heater and sink came as open shells. The Onshape import flags the shared Nebula and Bambu hotend reference bodies, which are visible in the assembly. Use these for visual comparison. No manufacturing files are released in this study.
- **DD19 - Installed hotends.glb** is the portable 3D preview, with detailed ducts. **DD19 - Installed clearance.pdf** is the A2 landscape comparison drawing. **DD19 - Measurements.csv** holds the key dimensions in mm and geometric angles in degrees.
- Geometry sources include the V17 project, [Voron DownDraft CAD](https://github.com/VoronDesign/voron-downdraft/tree/1115c4d4385810d5888dcd6253a4f9667c77f058/CAD), [Voron mount and fan compatibility](https://github.com/VoronDesign/voron-downdraft/blob/main/HARDWARE_COMPATIBILITY_LIST.md), [Dragon HF](https://github.com/Phaetus/Dragon-HF/tree/b2a8a226539c826e9543f87b136d7d26afa7cccf/Product%20Model), [Chube Compact integration model](https://www.chubehotends.com/integrations) and [Rapido UHF](https://github.com/Phaetus/Rapido/tree/ca025effebbf63a48dda88ec3a6039fd3c081f0a/Product%20Model).
