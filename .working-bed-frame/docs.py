from pathlib import Path
import os
R=Path(os.environ['R']);D=Path(os.environ['OUT'])
base='https://cad.onshape.com/documents/12806493c3a87c66acf6a985/'
doc=base+'w/3e161f1f36122bea34701aed/e/'
m='e1fc7d536dc0dd2fdafa8b66'
links=f'[Main printer]({doc+m}) · [V18 before retrofit]({base}v/feae47abcc68ee96b722c896/e/{m}) · [V20 with frame]({base}v/8224574efdc220af7223a89c/e/{m})'
tabs=f'[20 Magnetic lift]({doc}2f66a79cf1aec021b9964c3c) · [26 Frame source]({doc}efcd08f081f0f52baa738b8c) · [27 Placement and wiring]({doc}e7108e94a08d22af26c5d24e)'
brief='The moving 2020 T-frame carries the plate and the stock R2 WAGO holder. The exit stay bolts into the lower slot of the centre rail. The rear cover remains fixed to the printer. The magnetic ball centres retain the original kinematics. The plate sits **15.9 mm higher** along its local normal, so earlier upper-clearance results no longer apply.'
notes=f'''# Trident R2 250 · Tilting 2020 frame

{links}

{tabs}

**CAD fit study. Keep the machine cold, unplugged and independently supported during fitting.** The three magnetic seats are open. This design adds moving mass and height. Retention, machined hardware, loaded motion, thermal expansion, cable performance and electrical protection need validation before powered operation.

{brief}

![Bed assembly seen from below](Frame%20underside.png)

[Side view with the lid off](Tilting%20frame.png) · [Terminal and tie detail](Cable%20closeup.png) · [WAGOs from below](Rail%20terminals.png) · [H2S print project](H2S%20-%20T%20frame%20cable%20supports.3mf)

## What changed

The stock 250 uses a 370 mm F crossbar and a 232 mm G centre rail. I checked their solids against the nonplanar arms at the proposed rail height. At 30° the stock F hits the left arm at 220° and the right arm at 320°. It reaches a side duct at 90°. Stock G reaches the rear arm at 106°. These are sample directions. Both rails fit at level, which hides the problem. The shorter cuts keep the original T intersection, three mounting axes and R2 side-slot connector positions.

The plate, silicone heater, fuse, earth screw and spring sheet move together. The upper plate screws engage T-nuts through the R2 knurled spacers. Three separate double-ended metal studs below the profiles connect to the Ø12 mm magnetic balls. Do not bolt the three Z carriages together. The R2 GE5C support pieces are omitted because this printer uses sliding ball seats.

## Parts for a cold fit

| Qty | Component | Nominal position or use |
|---:|---|---|
| 1 | F, 20 × 20 × 270 mm, HFS5-compatible | Front crossbar. Centred access hole at 135 mm. Ball and plate axes 15 mm from either end. |
| 1 | G, 20 × 20 × 210 mm, HFS5-compatible | Stem, tapped at the front joint for the M5 fastener. Rear plate and ball axes 195 mm from its front end. |
| 1 | M5 × 16 button head | Blind T joint as in the [R2 manual, p. 173](https://raw.githubusercontent.com/VoronDesign/Voron-Trident/main/Manual/Assembly_Manual_Trident.pdf#page=173). |
| 3 each | M3 × 16 socket heads, M3 T-nuts and M4 knurled nuts as 8 mm spacers | Existing 6.35 mm bed. Preserve thermal expansion per [p. 184](https://raw.githubusercontent.com/VoronDesign/Voron-Trident/main/Manual/Assembly_Manual_Trident.pdf#page=184). |
| 3 | Custom metal ball studs and three M5 T-nuts | [Stud model](Ball%20stud%20-%20machined%20reference.step). Ø10 × 20 mm shoulder, 8 mm across flats, nominal M5 ends extending 6.7 mm into each ball and 5.5 mm towards the rail. Confirm threads, engagement, tool access and locking before machining. |
| 1 set | R2 holder, 3 WAGO 221-412, 2 M5 × 10 button heads and 2 M5 T-nuts | Left side slot of G. Screw axes 129.64 and 189.59 mm from G's front end. |
| 1 set | Cable stay, 2 M5 × 10 button heads, 2 M5 T-nuts, 2 narrow cable ties | Underside of G. Screw axes 97.2 and 113.2 mm from G's front end. |
| 1 | Existing inside cover and moving saddle | Carry over the existing tray, cover, mounts and ties. No chain. |

The stud STEP represents threads by plain cylinders. The T-nut and tapped-core models use clearance proxies. They do not define manufacturing tolerances. The connector bodies have a small relief to fit the original holder lip. The printed holder is the unmodified Voron STL.

### Wiring

The [stock WAGO mount and wiring diagrams](https://raw.githubusercontent.com/VoronDesign/Voron-Trident/main/Manual/Assembly_Manual_Trident.pdf#page=186) and [bed circuit and strain relief diagrams](https://raw.githubusercontent.com/VoronDesign/Voron-Trident/main/Manual/Assembly_Manual_Trident.pdf#page=243) set the layout. The three connectors occupy the same rail face as stock. The new stay keeps the moving cable clear of the terminal levers. The thermistor pair bypasses the three connectors. The heater, thermal fuse and protective-earth leads are separate solid references. The sleeves and leads use teal for CAD visibility only. The five bay leads end before the actual terminal points. No mechanical Z switch or toolhead wiring was added.

The ties are routing references. Verify the actual strain relief and insulation, including where wires pass above the rail and below the heater. The reference sleeve is Ø8.5 mm. Its upper return radius is 28.5 mm, but the short flexible bend reaches about 10.6 mm centreline radius in the sampled study. The previous deck-entry study left about 0.63 mm to nearby metal before edge protection. Do not assume a real loom can follow those bends or pass safely through that notch. Confirm dynamic bend limits and protected clearances, and verify the [Voron electrical requirements](https://docs.vorondesign.com/build/electrical/index.html) before any powered use.

### Printing

The one-plate 3MF holds the new [stay](Bed%20cable%20stay.stl) and [original holder](wago_221-412_mount.stl) in print orientation. Reuse the holder if already printed. Black ASA, 0.4 mm nozzle, 0.20 mm layers, four walls, 26% gyroid and 6 mm outer brims. The final H2S test slice estimated 16.46 g and 1 h 05 min with no supports or plate warnings. The CLI flagged T65535 while parsing the standard AMS unload sequence. The end script was checked against the installed H2S template. Re-slice the editable project before printing. No G-code or physical print is supplied.

### Onshape controls and checks

In Main, filter by **T frame** or **Bed wire**. In tab 20 double-click the original bed pose feature to change lift, tilt or heading. The **R2 tilting T frame 1** feature consumes the 57 bodies from tab 26, replaces the three old posts, raises the ten plate components and rebuilds the teal loop. The old **Teal bed harness 1** remains suppressed. For a bed-only comparison suppress the new T-frame feature first and then unsuppress the old harness. V18 preserves the entire earlier printer.

Onshape regenerated 189 parts in tab 20, including at a level preview. A 30° preview at 330° and +49 mm lift triggered the raised-frame warning. The saved state is 15° at 330° and 0 mm centre lift. The new warning is conservative. It checks the highest transformed plate corner against Z −211 mm, regardless of head XY. It may flag a clear pose. It neither limits physical travel nor certifies any unflagged pose.

- [Arm sweep](Arm%20sweep.csv) covers 10,801 orientations with three independently translating supports. Minimum sampled separation of the added frame and bed wiring from the arms was 7.18 mm left, 7.11 mm right and 4.60 mm rear. This check excludes the studs, the ball contacts, the moving sleeve and the stationary parts. Existing post and seat checks do not establish retention.
- [Fit samples](Fit%20samples.csv) cover level plus six tilt angles in 5° steps and 24 headings in 15° steps. The moving plate group and parked geometry cleared at zero lift across these 145 samples. At the upper carriage limits 14 samples contacted the parked gantry or toolhead, of which six also contacted fixed geometry. The first sampled conflicts occurred at 20° tilt. Stay away from these limits. The saved pose cleared the stationary reference and parked head. The CSV beam column is only the parked beam height comparison, not a safe lift estimate.
- Tests use saved R2 geometry and the existing motion model. They exclude arbitrary live head motion, a printed object, release of the magnetic seats, manufacturing tolerance, vibration and heat. Recheck nozzle clearance, Z travel and any new accessories before using the machine.

[Level STEP](T%20frame%20-%20level.step) · [Saved tilt STEP](T%20frame%20-%20saved%20tilt.step) · [Source STEP for 26](26%20R2%20tilting%20T%20frame.step). The two snapshots include the plate, ball interfaces, frame and harness. The surrounding printer and cover remain in Main. The renders omit selected components for visibility.

The [Voron R2 CAD](https://github.com/VoronDesign/Voron-Trident/tree/VTr2-20260624/CAD) supplied extrusion profiles, original connector assembly and hardware. The [stock WAGO holder](https://github.com/VoronDesign/Voron-Trident/blob/main/STLs/Z_Assembly/wago_221-412_mount.stl) matches the local Voron checkout. See [Voron license](Voron%20LICENSE). Run [Source/rebuild.py](Source/rebuild.py) with CadQuery 2.8, NumPy, SciPy and trimesh to regenerate the STEP snapshots and custom stay in a Rebuilt directory.
'''
(D/'Read me.md').write_text(notes)
f=R/'Read me.md';s=f.read_text()
if '## Tilting 2020 frame' not in s:
 s=s.replace('## Installed lift and clearance',f'''## Tilting 2020 frame · V20

{links}

{tabs}

{brief}

[Frame and mounting guide](T-frame/Read%20me.md) · [One-plate printing](T-frame/H2S%20-%20T%20frame%20cable%20supports.3mf) · [T-frame files](R2%20250%20-%20Tilting%20T%20frame.zip)

## Installed lift and clearance''',1)
 s=s.replace('Suppress the harness and cover features together to preview the original lift. The **Teal bed harness 1** feature now follows the cover in tab 20.','The V20 **R2 tilting T frame 1** feature replaces the suppressed V18 **Teal bed harness 1** feature.').replace('[Harness study](Bed%20wiring/Read%20me.md)','[Previous V18 harness study](Bed%20wiring/Read%20me.md)')
 s=s.replace('The [full check](Four-wall','The earlier pre-frame [full check](Four-wall')
 s=s.replace('The four-wall holders,','Use the V20 clearance study above for the updated bed height. The four-wall holders,',1)
 f.write_text(s)
for p in [R/'Bed wiring'/'Read me.md',R/'Inside bed cable cover'/'Read me.md']:
 q=p.read_text()
 if 'current V20 frame' not in q:
  h,t=q.split('\n',1)
  p.write_text(h+'\n\n**Revision note.** The [current V20 frame](../T-frame/Read%20me.md) keeps the cover, tray and saddle. It replaces the V18 plate-mounted harness below with a rail-mounted WAGO holder and stay. Use the new guide for the moving frame and upper clearance.\n'+t)
