# Trident R2 250 · Hybrid V2 in Main

[Open assembly 00](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/e1fc7d536dc0dd2fdafa8b66) · [Edit tab 20](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/2f66a79cf1aec021b9964c3c) · [BOM in Onshape](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/a3f9f21ea5587fc1df1722a7) · [V37 installed](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/v/67d39e98ba40b4123a34fb12/e/e1fc7d536dc0dd2fdafa8b66) · [V36 magnetic reference](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/v/9d268dd499e4786546aa2f50/e/e1fc7d536dc0dd2fdafa8b66)

The three sliding sockets and short MGN12C carriages are installed in Main. The existing pose control drives all three. The saved bed is level at +65 mm. The final feature in tab 20 switches the hardware. Suppress **Hybrid V2 radial lift 1** to recover the earlier magnetic seats. Leave **Import 1**, the frame and the wiring features active.

![V2 installed in the main printer](Screenshots/Installed%20in%20Main.jpg)

## Order sheet

[Illustrated BOM](V37%20Hybrid%20V2%20-%20Illustrated%20BOM.pdf) · [CSV](V37%20order%20list.csv) · [Interactive design and assembly comparison](Explore%20Hybrid%20V2.html)

The nine V2 lines were present in the cart at the 15 December 2026 check. No purchases were made. The AliExpress links include SKU references. Match the option labels and screenshots if the store opens another variant. The cart also contained selected M3 extrusion nuts and springs outside this order. The T-nut pack below is optional if you have three suitable M5 nuts.

| Item | Option in cart | Used | Order quantity | Goods, NOK |
|---|---|---:|---:|---:|
| [Rail and short block](https://www.aliexpress.com/item/1005008502351275.html?sku_id=12000045451472260) | MGN12C/100mm | 3 | 3 × 1 | 263.40 |
| [Rail screws](https://www.aliexpress.com/item/32810872544.html?sku_id=12000037536050577) | 12.9 Class steel/M3 50pcs/8mm | 12 | 1 × 50 | 19.39 |
| [Clamp screws](https://www.aliexpress.com/item/32810872544.html?sku_id=12000037536050587) | 12.9 Class steel/M3 50pcs/20mm | 12 | 1 × 50 | 29.24 |
| [Threaded steel ball](https://www.aliexpress.com/item/1005013165916885.html?sku_id=12000060386815014) | 16mm/M5 | 3 | 3 × 1 | 101.22 |
| [Flat-point set screw](https://www.aliexpress.com/item/1005002207643064.html?sku_id=12000019277352466) | M5(20PCS)/30mm | 3 | 1 × 20 | 27.66 |
| [Round steel sleeve](https://www.aliexpress.com/item/1005008175915661.html?sku_id=12000044115400959) | 5x7x8mm(5Pcs) | 3 | 1 × 5 | 13.68 |
| [Threaded hex spacer](https://www.aliexpress.com/item/1005008685351631.html?sku_id=12000046234928007) | M5x8x10mm 2pcs | 3 | 2 × 2 | 31.90 |
| [Heat-set inserts](https://www.aliexpress.com/item/1005007197864691.html?sku_id=12000039997332402) | 30pcs | 24 | 1 × 30 | 30.68 |
| [Lower-slot T-nuts](https://www.aliexpress.com/item/1005003678960619.html?sku_id=12000026771328224) | 50pcs/2020 - M5 | 3 | 1 × 50 | 64.50 |

**Two checks before checkout.** Confirm that the 16 mm M5 ball has an 8 mm seating flat, 15 mm overall height and 7 mm usable thread depth. The sleeve in the cart has a nominal 5 mm bore. The model calls for 5.4 mm ID, 7 mm OD and 8 mm length. Confirm a free fit on the stud or request the exact bore. The rail solids use the supplier reference and the ball uses a nominal profile. These are dimension checks for the AliExpress alternatives.

The [cheaper ball candidate](https://www.aliexpress.com/item/1005013345120482.html) is an alternative to row 04. Its flat and thread depth also need verification. Quantities and screenshots reflect the current cart. Do not order both sets.

## Installation and verification

- The [installed STEP](CAD/V37%20Hybrid%20V2%20installed.step) is the 258-solid AP242 export of tab 20 at the saved pose. The live assembly retains the moving T-frame, existing cable cover, circuit routing, forward WAGOs and MultiHead Zero. The [interactive comparison](Explore%20Hybrid%20V2.html) illustrates the earlier trial geometry. The installed STEP and Main take precedence for the current wiring and probe.
- [29P](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/99da2b5a067939f0af1033e2) supplies 63 replacement solids. [29Q](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/3e847409f1a4de4bb0d779f2) removes the 33 former guide and stud bodies at regeneration time, then places the 63 bodies on the three radial paths. Its source and the input STEP are in CAD. The 29P input alone is only the replacement geometry at the zero-lift datum.
- The [export check](CAD/V37%20placement%20check.csv) matched every replacement body uniquely by bounding-box center and size. All 258 solids reopened as valid. At the saved pose, the check found no intersection volume above 0.001 mm³ between a new solid and a retained solid in the lift. This check covers the lift only.
- The [15° preview](Screenshots/Tilted%20preview.jpg) regenerated the full feature stack at 330° downhill and zero center lift. After previewing, the bed was returned to its saved pose. The [10,801-pose study](CAD/Travel.csv) is the earlier V2 travel study. Its minimum stop reserve is 3.11 mm. It does not cover every combination of toolhead, wire, part and Z travel in V37.

## First cold fit

Start with the [front-left 3MF](H2S%20-%20V2%20front%20left%20fit.3mf) or [individual parts](Fit%20parts/). The [exploded STEP](CAD/V2%20exploded%20-%20front%20left.step) shows the assembly order. Print one arm of each handedness and three seats and three top clamps for the full set. The H2S trial plate is an editable project. Re-slice and check the end routine. A prior trial slice flagged T65535 in the AMS unload sequence. No ready-to-run G-code is included.

Use a cold independently supported dummy load to check travel, play, stud locking and retention. Friction, tolerance, thermal creep, real-world load capacity and nozzle clearance under power remain unverified.

[Voron R2 source](https://github.com/VoronDesign/Voron-Trident/tree/VTr2-20260624/CAD) · [Reference rail](https://www.damencnc.com/en/hiwin-profile-rail-mgnr12r100hm-l-100mm-e1-e2-12-5mm/a7265) · [Reference carriage](https://www.damencnc.com/en/hiwin-carriage-mgn-narrow-type-mgn-12-c-z0-hm-short/a1947)
