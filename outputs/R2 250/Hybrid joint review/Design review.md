# Trident R2 250 · Review of the V37 sliding joint

15 December 2026 · [V37 lift in Onshape](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/v/67d39e98ba40b4123a34fb12/e/2f66a79cf1aec021b9964c3c) · [Installed STEP](../Hybrid%20Main/CAD/V37%20Hybrid%20V2%20installed.step) · [Reproduce the geometry checks](check.py)

**Keep the three radial guides. Prototype one machined, preloaded socket on the front left before ordering three sets.** The aim here is repeatable motion at operating temperature, positive retention and easy service while keeping the Trident bed, drive layout and 30° design target. V37 is a fit prototype. The changes below are a design proposal.

## What the geometry tells us

The [installed export](../Hybrid%20Main/CAD/V37%20Hybrid%20V2%20installed.step) contains three 8 mm radius balls, six 8.075 mm radius bearing faces and three openings of radius 6.94924 mm. The seat and cap meet on a flat split face. Tightening the four M3 screws secures the halves to the carriage. Once the faces touch, screw torque cannot set a repeatable bearing preload.

| Check | Result | Significance |
|---|---:|---|
| Radial clearance, concentric ball | 0.075 mm | Ideal CAD dimensions. Print shrinkage, wear and heat change this. |
| Axial movement from lower seat to upper lip at level | 0.224 mm | A single centred joint under full load reversal. Gravity may keep the ball seated throughout a print. |
| Sleeve to opening at 30°, ball centred | 0.462 mm | Local shortest clearance to the Ø7 sleeve at the lip. Falls to 0.424 mm when seated directly below centre. |
| Minimum slider stop reserve | 3.112 mm | Rear, 30° tilt and 0° heading, sampled at zero centre lift. |
| Rear stop at 35° pure side tilt | 0.872 mm beyond stop | Extra angular capacity in the joint is for tolerance. The rest of the stage still limits travel. |

At level the ball rests with its centre 0.075 mm below the socket centre. The upper opening is 4.11263 mm above that centre. At first contact with its rim the ball centre is 4.11263 − √(8² − 6.94924²) = 0.14929 mm above centre. The span is 0.22429 mm. This is a geometric limit for a straight, centred lift of one unloaded support. It is neither a measured backlash value nor a predicted nozzle error. Full printer motion, support loads, cable forces, bearing friction, thermal drift and manufacturing tolerances remain unverified.

## What to keep

The sequence of vertical drive, passive horizontal translation and spherical rotation is a known [3-PPS parallel mechanism](https://www.mdpi.com/2075-1702/11/2/260#sec2-machines-11-00260). A [precision tilt-stage study](https://www.euspen.eu/knowledge-base/ICE10191.pdf) uses the same joint sequence with flexures. These are architecture references only. Our stroke, temperature and angular travel require separate validation.

The two [R2 models](../MK1%20comparison/Read%20me.md) at 30° use the same pivot triangle. The [paired study](../MK1%20comparison/Travel%20and%20contact.csv) and [V2 sweep](../Hybrid%20Main/CAD/Travel.csv) agree on radial travel in all 10,801 samples. Across 360 headings at 30°, each radial front slide uses 36.27 mm and the rear uses 38.85 mm. Our fixed-pivot reference uses 66.09 mm in front and 31.71 mm at the rear. [MELT](https://melt3d.eu/#product) advertises three screws and up to 45°. The fixed-pivot model is our interpretation on the R2 geometry. Its travel figures do not describe MELT's internals.

Keep the 100 mm MGN12C sets, existing Z drives and vertical guides, T-frame and bed stack. Preserve the pivots 25 mm below the extrusion underside and 12 mm above the carriage face, the 15 × 20 mm M3 pattern, and the 28 × 34.6 mm lower shoe outline that hits the stops. The guide needs a flat, rigid seat. The [HIWIN MG catalogue, table 2-4-12](https://www.hiwin.com/wp-content/uploads/HIWIN-Linear-Guideway-Catalog.pdf#page=86) gives 0.050 mm over 200 mm for MG12 ZF/Z0 mounting flatness. Check the selected guide's own instructions. A machined aluminium arm with a flat locating face puts the rail screws into metal and removes the printed rail pad as a source of bending. Measure breakaway force before and after tightening.

## What to change first

1. **One-piece steel ball stud.** Replace the ball, M5 grub screw, round sleeve and hex coupling with a polished Ø16 ball, relieved neck, integral shoulder, spanner flats and an M5 × 0.8 end for the existing T-nut. Keep the centre-to-shoulder dimension at 25 mm. Check the shoulder passes through the retainer during assembly. Specify ball form, finish, neck radius, strength, thread engagement and retention with the shop. The [RS reference](https://docs.rs-online.com/03c8/0900766b815e1fc6.pdf) is a knob. The AliExpress ball also lacks verified bearing performance. [PYT Parts](https://pytparts.de/en/precision-balls/machined-balls) offers shanked balls to drawing. Request a single-piece sample explicitly. No exact stock replacement, price or suitability has been confirmed.
2. **Fixed lower cup in a metal shoe.** Machine the same carrier for all three. Register a replaceable bearing liner against a hard shoulder. The load path runs from ball to liner, shoe and carriage. [igus iglidur J350 bar stock](https://www.igus.eu/product/barstock_round_rod_J350) is a candidate for liner trials. Its [material data](https://www.igus.eu/plain-bearing/materials/continuous-operation/iglidur-j350-material-data) describe sliding against steel. Actual start-up friction, creep and wear need testing with this ball, temperature and contact shape.
3. **Separate preload and capture.** Let a light annular spring push an upper wear ring against the ball. Keep the lower cup fixed. A rigid metal cap bolts down on metal shoulders and traps the ball even if preload is lost. This borrows the [spring-loaded socket principle](https://www.moogparts.com/technologies/videos/cover-plate-belleville-washer.html). Use a guided ring with space for thermal growth. Choose force from measured unloading and drag. Excess preload causes stick-slip. Do not use loose screws to adjust fit.
4. **Package it before ordering.** Screw centres sit 12.5 mm from the ball axis. The existing Ø6 head recesses leave a 9.5 mm radius to the nearest recess edge at head height. A Ø19 mm ring there would have zero wall. Place the ring below the recesses or change the cap and fastener layout. Recalculate screw lengths and measure the blind carriage threads. Preserve a metal retaining lip and test a 35° local clearance target in every direction. Check the neck fillet, washer, lip and frame together. Recheck the whole bed separately at 30°. The ring, spring and new stud are not fit-checked parts.

## Why the obvious stock choices fall short

- [DIN 71802](https://live-katalog.ganternorm.com/pdf/ganter/en/71802.pdf) gives 15° with the catch and 18° without. Either falls short.
- [HEPHAIST SRJ006C and SRJ008C](https://www.hephaist.co.jp/e/products/bearing_srj.html) have preloaded rolling contact and ±30° swing, with no angular reserve at the target. They require an adapter and a recess below the joint. The 008 uses M5 × 0.5. The [manufacturer's operating notes, section 4](https://www.hephaist.co.jp/img/products/tech_info/SRJ_REV004.pdf) specify 5–40 °C and restrict shaft rotation. Confirm local temperatures and allowable twist before considering one. The heated plate setpoint alone does not establish joint temperature.

## Decision test

Begin with one cold, independently supported dummy fixture. Use the same load and lever arm for both designs. Indicate between the shoe and stud to isolate bearing motion, then between the frame and dummy bed to include arm flex. Measure lift under a recorded reversing force, torque to start tilting, sliding force, return to zero and any sticking. Repeat at level, 15° and 30° in several directions, after representative thermal soak and after repeated cycles. Record temperature at the socket and rail, plus any change in screw retention or wear. Check mechanical capture separately with the spring unloaded. Establish the required retention load from the actual bed mass, off-centre part load, cable pull and acceleration before proof testing.

A proposed starting target is **≤0.02 mm return error at the bed surface** under the same reference load, cold and warm, for a 0.20 mm layer. This allocates 10% of that layer to this check. Use the thinnest intended layer to refine the budget. No powered operating range, preload, payload or service life has been established. Leave the existing V37 assembly and BOM as the comparison baseline.
