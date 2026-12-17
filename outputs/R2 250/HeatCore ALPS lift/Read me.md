# Trident R2 250 · HeatCore 4 UHF Lite ALPS

**Front lift concept · 15 December 2026**

[Watch a swap and probe cycle](Front%20lift%20and%20nozzle%20probe.mp4) · [Inspect the released tool](HC4%20-%20released.glb) · [Open the original printer in Main](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/e1fc7d536dc0dd2fdafa8b66)

The 65 mm ALPS assembly fits between the existing CPAP outlets when the mounting face moves up 8.2 mm. The red cartridge keeps its own loaded filament path, feed wheels, cold-side fan, hotend, sensor electronics and cable bundle. The motor and part cooling remain on the shared head. The five positions illustrate the full installation. Build one instrumented cartridge first to check the sensor under real cable pull, followed by a second for transfer tests.

This is a local CAD packaging prototype. No Onshape changes were made. The proposed separate workspace remains **01 Tridnet R2 Nonplanar Toolchanger**. Confirm live machine datums and hardware before detailing. There are no production tolerances, print files, control macros or powered-machine instructions in this package.

## Inspect the assembly

![HC4 with the shared receiver](A%20-%20Tool%20and%20carriage.png)

| STEP file | Contents and datum |
|---|---|
| [01 · Adapter study](01%20-%20ALPS%20adapter%20study.step) | Upper adapter, separate guide and spine. The nozzle tip is at the origin. |
| [02 · Seated head](02%20-%20Seated%20head%20concept.step) | The 20 supplier parts, carrier, fan, approximate board, feed system, receiver and CPAP envelopes in nozzle coordinates. |
| [03 · Lift assembly](03%20-%20Five%20tools%20at%20exchange.step) | Five cartridges, front lift and shared head at the centre station in R2 coordinates. The chassis is in the GLB views. |

STEP geometry is in millimetres. X points right, Y toward the rear and Z up. All three STEP files were reimported and passed OpenCascade shape-validity checks. They contain multiple components and intentional contact surfaces. Treat the drive key, feed gears, switch targets, latch, fan brackets, board holder, belt drive, safety catch provision and hose manifold as layouts for further detailing. The CPAP bridge represents its outer envelope. Flexible lines and decoration are only in the GLB and rendered views. GLB units are metres.

## The pressure path

![ALPS stack, parked nozzle and touch-off](B%20-%20ALPS%20and%20probing.png)

The nozzle loads the sensor through the HeatCore stack. Clamp only the fixed top plate. The fan mounts on the upper carrier. Retain the PTFE and main cable at the cold end and put a slack bend in the gauge lead. A rigid lower brace, taut heater lead, or tight filament guide across the moving side could divert probe force. Confirm the behaviour with filament loaded and the complete tether installed.

The [Mellow assembly](https://github.com/Mellow-3D/HeatCore-4/blob/5fef6c1822361e9131c49b01a0e6fbee995dbe21/HeatCore%204%20and%20ALPS.stp) matches local H.step, Git blob 3411000997fe3a47a32389b3ab3d6eef9e506bc1. All 20 parts are present. The ring occupies approximately Z 55.3–62.0 and the upper plate Z 62–65. The complete height change is 8.2 mm because the ring nests into the lower assembly. The old non-ALPS model omitted the ring and its hardware. The unchanged vendor solids have small internal intersections between the sensor and tube or sink. Preserve the 65 mm external datum and confirm real internal clearances and engagement.

The [published drawing](https://ueeshop.ly200-cdn.com/u_file/UPBE/UPBE311/2604/14/photo/8.png) and CAD support an 11.3 mm square pattern. The adapter uses four Ø2.8 clearance holes on 11.314 mm centres, M2.5 screw proxies, a 4.25 mm flange and a central Ø4.4 guide opening. Confirm supplier threads and blind depth before selecting fasteners. The ~35 × 14 mm controller is an estimate from [Mellow's board illustration](https://ueeshop.ly200-cdn.com/u_file/UPBE/UPBE311/2604/14/photo/6.jpg). Check both plugs, button access, USB clearance and the central hole on the purchased board. [Inspect the proposed sensor loop](ALPS%20-%20service%20path.glb).

The drip tray has a nominal 2 mm gap under the parked nozzle. The two compliant wipe fins project 0.25 mm above the unloaded tip. In the static mesh they touch only during approximately 8.25–11.75 mm of straight withdrawal or insertion. The movie omits fin deformation. Check wiping force, heat resistance, wear, clearance and debris collection before using the sensor. The controller must distinguish wiping from bed contact.

## Front lift

![Raised and lowered views](C%20-%20Front%20lift.png)

[Parked printer](R2%20-%20parked.glb) · [Lowered printer](R2%20-%20handoff.glb) · [Lift sweep](Bar%20lift.csv) · [Parked XY samples](Parked%20lift.csv) · [Withdrawal samples](Insertion.csv)

- The five stations are at X −315, −255, −195, −135 and −75. All present their tips at Y 64, Z −215.45. The lift moves 198 mm vertically. The upper guide reaches about 232 mm above the frame. The prior front-left cutter station is omitted in this variant.
- The nozzle remains 10 mm below the old Main tip, following the previous changer study. The level T-frame sheet at −278.4 reaches the proposed tip with 62.95 mm of centre lift. That leaves 2.05 mm to the nominal 65 mm upper stroke. Verify homing, overtravel protection and mechanical retention independently.
- A stationary carriage at Y 169 leaves 54 mm in the sampled envelope check as the bar moves. The closest sampled bar-to-chassis gap was 1.2 mm. The 121 parked-bar XY samples over 250 × 250 mm had no rigid hits. The smallest sampled clearance to the static frame and parked assembly was 4.02 mm. The test included simplified boxes for parked tools. It excludes moving belts, the part and tilted bed, real cable deflection, end play and thermal growth.
- At the deployed height the rack crosses the front print area. Verify the complete print and tilted-bed envelope before every descent. The underside of the tray extends 5.65 mm below tip height. Provide independent hard stops, positive retention on power loss, rack position feedback, tool identification and a verified latch signal. Neither the motor nor the nominal CAD gaps establish load capacity.
- A 60 mm insertion sweep in 0.25 mm increments found 5.50 mm minimum from hotend to ducts and 1.18 mm from the cartridge hardware and local wiring to ducts. A missed minimum between samples can be up to 0.125 mm smaller from spacing alone. The tiny gaps at rollers and dock studs represent nominal mating positions. Set preload and fit on a physical fixture.

## Cable and PTFE travel

![Proposed external return wheel](D%20-%20Optional%20take-up.png)

[Two positions of the optional take-up](Optional%20slack%20take-up.glb) · [Routing samples summary](Tether%20check.txt)

Each tool has a separate path through a sliding guide. The sampled reference curves span 143.7 mm parked high, 341.7 mm parked low and up to 481.8 mm at the opposite front corner. The approximately 338.1 mm difference needs external slack management. The mockup separates the tube and loom by 9 mm horizontally at the guide. Minimum sampled clearance between paired lines was only 0.28 mm during diagonal travel. Reserve extra margin and validate friction, bend stiffness, connector load and strain relief. The plotted minimum bend radius of 40 mm is a modelling choice.

An optional two-leg return with a 45 mm bend radius could store this difference with 169 mm of wheel travel. It adds height, reaching about 366 mm above the frame in total. This separate layout still needs supports, an appropriate tension mechanism, end stops and a controlled path for each pair. The flexible CPAP hose is illustrated only. No full dynamic simulation of any hose or cable has been performed.

## Nonplanar clearance

![Local slope study](E%20-%20Local%20slope%20limit.png)

[Clearance by nozzle gap](Slope%20by%20gap.csv) · The original 0.75 mm rim convention gives 31.34° at the bare HC4 and 24.85° at the assembled head. The limiting outlet point is about 26.86 mm from the nozzle axis and 12.10 mm above the tip.

For a plane crossing the nozzle axis a vertical distance g below the tip, the local all-direction bound is the minimum of atan2(z + g, r) over the surface mesh. At g = 0.20 mm, first contact occurs at 24.60°. At 20° the critical duct corner has 2.52 mm of vertical space, while the nozzle flat has only about 0.07 mm in its worst direction. These ideal local angles do not certify a 20° machine tilt. The previous T-frame study found upper-stroke conflicts at some 20° poses.

## Klipper and bench checks

Use one designated ALPS tool as the initial reference. Keep individual sensor channels isolated. A single configured probe must be associated with the correct locked cartridge. The other boards in the full mockup show possible expansion. Selecting multiple probes, independent heaters and the fault-handling strategy still need a controller design. Do not tie multiple probe outputs together.

1. With the bed independently supported, check the upper plate, fasteners, cable slack, full lift, wipe clearance and repeated seating cold. The R2 magnetic seats are open. Confirm positive retention and clearance before powered motion.
2. Follow [Mellow's ALPS guidance](https://mellow.klipper.cn/en/docs/ProductDoc/ExtensionBoard/fly-alps/) and [Klipper example](https://mellow.klipper.cn/en/docs/ProductDoc/ExtensionBoard/fly-alps/klipper/). Confirm sensor identity, threshold, trigger and release manually, with an independent Z limit available. Keep sensing disarmed during docking and wiping. Verify the nozzle is clean and the lift parked before arming.
3. Check [PROBE_ACCURACY](https://www.klipper3d.org/Probe_Calibrate.html) at the centre and corners, after repeated reseating, at different cable pulls and after temperature stabilizes. Record the within-run range and the shift in mean between runs. Klipper flags a range above 0.025 mm as unsuitable for typical bed levelling. A stable single run does not prove repeatability across tool changes.
4. For the three Trident Z drives use [Z_TILT_ADJUST](https://www.klipper3d.org/Config_Reference.html#z_tilt) at the level reference, then mesh. Each nozzle senses on its own XY axis. Calibrate trigger Z and relative XYZ for each tool. Do not automatically apply a level-bed mesh to commanded nonplanar poses.
5. For parked preheat, verify the actual heater and temperature sensor, independent thermal shutdown, heatsink cooling, tool presence, power budget and safe standby behaviour. The animation demonstrates a possible sequence only. No physical probing, heating, extrusion, or repeatability test has been performed.
