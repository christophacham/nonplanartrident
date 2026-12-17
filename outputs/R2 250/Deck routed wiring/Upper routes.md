# Upper harness routing references

[Main printer](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/e1fc7d536dc0dd2fdafa8b66)

All lengths and endpoints are in installed millimeters. X increases to the right, Y towards the rear and Z upwards. The Python definitions use the parent layout's rounded centerlines and are intended for the complete assembly. The final rounded paths come from the parent revision step, including its rear servo and toolhead drop edits. Keep those edits when reproducing the geometry.

| ID | Source | End in electronics bay | Outside diameter |
| --- | --- | --- | --- |
| M01 | B motor at rear left | −369.5, 374, −531 | 4.2 |
| M02 | A motor at rear right | −14.1, 376.1, −531 | 4.2 |
| M03 | [37 servo](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/74fdb1af38370db3e1b0630e) at −373.4, 390.1, −495 | −375.2, 373, −531 | 3.2 |
| M04 | [42 SHT36](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/5c9652d234696e826236ec14) at −165.5, 364, −483 | −17.8, 371.6, −531 | 6 |
| M06 | Left 12032 slot | −373.2, 376.8, −531 | 2.6 |
| M07 | Right 12032 slot | −21, 376.5, −531 | 2.6 |
| M08 | Eco blower exit reference | −22.2, 370.5, −531 | 2.6 |

M05 is intentionally vacant for sensorless XY. The existing fixed rear loom clip is offset 8.5 mm from the old design. The SHT36 cable crosses above the deck to the rear right corner, bypassing the solid Z motor mount and cover. The existing cutter lead occupies the left upper rail, six clips and three rear anchors. Its modeled end is already 5 mm above the lower extrusion. Start the service bend earlier when fitting a real cable. Turn radii in the rear corners are tight. The closest Eco route clearance to the CAN loom is approximately 0.24 mm in the static model. Verify real jackets, bend radii, supports and edge protection.

## Toolhead

[30A](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/f37a909269a966ee36039a0c) is the CPAP head. Its heater body includes red, black and white stubs. H01 and H02 continue the heater pair. H03 uses the white stub for a single green thermistor path envelope. H04 and H05 follow the 2510 hotend fan. H06 represents the sensor board at the carriage. H07 represents the Nebula extruder stepper. The two 4010s belong to the alternative 30B. These pathways approach indicative socket envelopes. Verify actual connectors and pinouts with the installed board.

The static geometry screen compared these centerline sweeps with the 31 and 32 archived solids, Nebula motor, 35 CPAP parts and carriage context. Socket entry, heater stub and fan case contacts are intentional. The CAD check cannot establish physical service slack, electrical ratings, tie locking clearance, positive support, fatigue life or the path over full XY travel.
