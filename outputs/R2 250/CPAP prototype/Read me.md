# DownDraft CPAP · Trident R2 250 · V8

**For the four-wall lift in Main**, use the [offset rear clip and updated cable route](../Four-wall%20truss%20arms/Movement%20check.md). The straight clip in this historical V8 kit interferes with the installed rear arm.

[Live CPAP printer](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/e1fc7d536dc0dd2fdafa8b66) · [Saved V8](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/v/4da1c35d0bdb7cee6bb21517/e/e1fc7d536dc0dd2fdafa8b66) · [V8 head](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/v/4da1c35d0bdb7cee6bb21517/e/f37a909269a966ee36039a0c) · [Interactive travel and flow](Travel%20and%20flow.html)

**Use 750 mm as the first blank. The CAD target is 706.5 mm of relaxed ribbed hose.** Preserve the blower cuff. Measure from the first rib at the end of its transition to the cut face, with the hose laid straight and unstretched. This prototype uses the Bambu hotend with the revised V20 pilot recess. Main uses the [integrated sides](../Integrated%20CPAP/Read%20me.md) with the same hose connection and cable route. The fan-pocket inserts and flow study below describe the archived V8 prototype.

## Two useful marks

| Segment | Length in CAD | Datum |
|---|---:|---|
| Rear riser | 201.1 mm | First rib at the Eco adapter to the middle of the original rear snap clip |
| Moving loop | 496.4 mm | Rear clip center to the rim of the toolhead boot |
| Engagement | 9.0 mm | From the boot rim into the cut-end socket |
| Total | 706.5 mm | Ribbed length including engagement, excluding the molded blower cuff |

1. Fit the original blower end first. Route up the inside of the rear panel through the existing clip on the rear 2020. Mark the actual center of the clip on the hose. If the real cuff is longer than the CAD reference, keep that actual mark.
2. From the clip mark, measure another **505 mm** toward the head. This is the candidate cut. The clip-to-cut dimension is the more reliable one when cuff lengths vary. Leave extra hose for adjustment and keep the loose end clear of the gantry.
3. The elbow points back and left, 44° from the leftward direction. Lay the loop toward the left with the cable underneath. Starting at the boot rim, the centers of the three paired clips are roughly 74, 166 and 258 mm along the hose. A fourth keeper sits about 19 mm above the rear clip. Let the cable slide and let each clip turn. Move a clip if it rubs.
4. With power off and the magnetic bed independently supported, hand-check both front and rear corners, edges, diagonals and direction changes. Keep the lid in the check. Watch the left rail, rear-left upright, cutter lever, vertical toolboard bracket and rear cable bend. Confirm the hose stays round and the connector sees no pull. If the real tube kinks near a 40 mm centerline radius or the clips snag, change the routing before cutting. Trim gradually and repeat the check. The 750 mm blank is stock for trimming. It is not the tested loop length.

## Cable allowance

The static [42 hose and umbilical](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/v/4da1c35d0bdb7cee6bb21517/e/5c9652d234696e826236ec14) contains about 840 mm of 6 mm cable from the SHT36 plug boot to a short tail above the rear deck. Its moving section in the illustrated position is about 516 mm. Other computed shapes use 534–539 mm. **Budget 550 mm free** between the end of the boot and the rear reference plane. The fixed run to the same tail adds 324 mm. Allow about **875 mm plus the remaining run to the controller**, with termination allowance. The cable tail stops 17 mm above the deck. No new deck opening or controller connection was made. Do not cut the electrical cable to the visible length.

The SHT36 V3 PCB outline, two 43.84 mm-spaced mounting holes and seven connector bodies came from the project's earlier FNPS CAD. The board sits behind the existing PCB36 bracket on nominal 3.52 mm spacers. The plug and boot are simplified fit envelopes. Confirm the board revision, seating height, bend radius, cable OD and strain relief. [Mellow identifies the CAN cable plug as XT30(2+2)-F](https://mellow.klipper.cn/en/docs/ProductDoc/ToolBoard/fly-sht36/sht36_v3/notes/can/).

## What changed

[35 Fork and SHT36](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/v/4da1c35d0bdb7cee6bb21517/e/0360044f5df645313eaedc71) carries the 30 head parts. The two hollow cassettes occupy the vacated blower pockets. The lower ports deliver air to the existing DD13 guide vanes. The oval side tubes fit through the open sides of the housings. The low fork slips into both sockets and fits over the existing rear tab, with a slot for a restraint. The front wave cover, silicone sock, 2510 heatsink fan, Nebula, Crossbow and FYSETC shuttle stay in place. The widest point on the new legs is about 90 mm across. The separate 42 studio is a static centered-pose hose and cable reference. It will not deform when the head is moved in Onshape.

The user-supplied [Mellow listing](https://www.aliexpress.com/item/1005004861341928.html) and photo identify a 1.8 m anti-fold hose described as 15 mm. I interpreted 15 mm as the clear bore. The 19 mm outside rib diameter follows the installed 19.2 mm clip. Rib spacing near 4.35 mm and inner profile are estimates. V8 has 162 rounded ribs. The 22 mm size refers to the original cuff. The head uses a separate flexible 9 mm grip socket over the bare tube. Measure the actual ribs before printing clips. Nominal diametral clearance at the existing rear clip is only 0.2 mm.

**Fit samples only.** The STEP files are positioned in printer coordinates. The STL set contains closed meshes in mm. Choose print orientation and review overhangs and trapped support. Try one cassette, a soft port gasket, a clip and the cut-end grip on scrap tubing first. The foam footprint assumes a compressed thickness of about 0.32 mm. The M2.5 retainers are nominal geometry with clearance holes. Specify a thread or insert and validate retention and sealing before using them. The small red joint bands indicate sleeve locations. The fork and curved legs may need splitting for FDM. Neither the push joints nor the grip boot have been pull-tested. Verify that the boot seals around the cut rib and clears the wires. V8 is a CAD prototype.

## Travel check

The nominal 250 × 250 mm bed was sampled on an 11 × 11 grid at 25 mm intervals. I used the 254 mm plate center, with the modeled nozzle X ranging from −320 to −70 mm and Y from 30.8 to 280.8 mm. No new rigid part or cuff intersected the checked static or co-moving structures in those 121 poses. The hose fit used 496.37 mm of free length. The spline fits came within 0.23 mm of that target. Cable fits used a separate elastic path through four sliding keeper locations with a 15.6 mm nominal spacing between centerlines. The cable has a separate allowance for motion.

| Measure over the 121 sampled fits | Smallest observed |
|---|---:|
| Hose centerline bend radius | 40.1 mm |
| Hose outside surface to top rails | 2.86 mm |
| Hose outside surface to nominal lid plane | 4.04 mm |
| Cable centerline bend radius | 15.6 mm |
| Cable to hose envelope | about 0.5 mm |
| Approximate clip envelope to rails, upright or lid | about 0.8 mm |

Hose and cable meshes were checked against the reference chassis, XY bridge, installed head and each other. Clip clearance is a simplified envelope estimate. Onshape returned no interference between the revised 35 and 42 sets in the saved pose. Earlier checks found internal contacts in the original blower assembly. This is a geometric study. The solver seeks a low-bending route separately at each point and does not predict how the actual hose will settle, stretch or move between poses. Belt motion, clip friction, the actual rib profile, full tool-changing motion, bed tilt extremes, gravity, thermal effects, acceleration, exact cable stiffness and strain relief remain unvalidated. The physical orientation of the board and cables matters. Do not infer guaranteed full travel.

## Airflow results

![Nozzle air speed](Nozzle%20airflow.png)

The [manufacturer's Eco Turbo repository](https://github.com/bigtreetech/Eco-Turbo-Kit) identifies the Nidec blower. The [Eco Turbo documentation](https://global.bttwiki.com/Eco%20Turbo%20Kit.html) lists 24 V input. I could not verify the Nidec pressure–flow curve. A WS7040 fan curve would refer to different hardware. These are **imposed inlet flow rates**. They do not establish a PWM setting, cooling rate or maximum attainable output.

| Total flow | Left / right | Mean air speed near nozzle | Head pressure | Modeled straight hose contribution |
|---:|---:|---:|---:|---:|
| 60 L/min | 29.4 / 30.6 L/min | 3.75 m/s | 151 Pa | 52 Pa |
| 110 L/min | 53.9 / 56.1 L/min | 7.06 m/s | 487 Pa | 146 Pa |
| 160 L/min | 78.4 / 81.7 L/min | 10.37 m/s | 1,022 Pa | 277 Pa |

At 110 L/min, the modeled subtotal is **about 0.63 kPa** with the shallow inner ripple assumption. The separate pressure budget gives examples with extra bend and adapter loss coefficients of 1 and 2. The bend losses are sensitivity allowances. The simulated hose model is a developed straight tube. Air speed is averaged on a 2–4 mm radius ring, 0.55 mm above a flat bed with a 0.20 mm nozzle gap. At 110 L/min the front and rear sectors were around 4.7 m/s, compared with 8.3–8.8 m/s on either side. The first change I would try after a bench test is adjusting outlet vane aim toward the weaker sectors. Retain the present splitter for the first test.

The 304,497-cell OpenFOAM v1912 cases model the elbow, fork, flattened risers, cassette plenums and retained ducts together with the Bambu hotend and bed air region. The fork, riser and cassette each produced a single enclosed air cavity when the intended ports were capped. The solver used steady incompressible RANS, k–ω SST, no-slip walls, a specified 15 mm inlet flow and a zero-gauge ambient pressure outlet. The 626,836-cell check at 110 L/min gave 7.09 m/s and 458 Pa. That check uses an extended ambient region as well as changed spacing. The near-nozzle mean differed by under 1%, pressure by about 6%. The net mass-flow imbalance was under 0.05% in the three primary cases. Upwind discretization, stepped walls, idealized sealed joints, the entry transition and wall treatment limit accuracy. The auxiliary cooling blowers and hotend fan flow were excluded.

Six separate axisymmetric tube calculations used a 5° wedge, a developed length of 706.47 mm, 15 mm minimum bore and 162 periods. Internal radial ripple was unknown. At 110 L/min the length-normalized losses were about 93 Pa for smooth walls, 150 Pa for 0.25 mm radial ripple and 318 Pa for 0.55 mm ripple. The finer 0.25 mm case gave 171 Pa and was still drifting. These are sensitivity cases. The CAD shows external corrugations with a smooth nominal bore. The table counts 688.5 mm of hose upstream of the head pressure sample to avoid counting the last 18 mm twice. No thermal, acoustic or blower-impeller simulation is included. A measured flow or static-pressure reading with this hose installed would be the best next calibration.

See the CSVs, solver logs and fields for the inputs and outputs. The GLB is a simplified review model. Use Onshape and STEP for geometry.
