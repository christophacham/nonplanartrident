# R2 250 · ALPS front lift and split-cone prototype

[01 Full printer](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/7c2549967772bf2b64bf8297) · [70 Lift and changer](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/8ecc37bff22c2de2c47e7346) · [71B Complete head](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/6a92aec31fde097169920d68) · [Motion study](ALPS%20F%20-%20transfer%20and%20probe.mp4)

**Choose F for the first instrumented test.** The two curved ducts give a wide opening for horizontal tool exchange, and the forced-flow model delivers more air to the weakest part of the ring. The gain depends on pressure. Retain J as the lower-restriction alternative and measure the Eco blower, hose and fork together before committing to a batch of five.

![Front rack and routing](Lift%20and%20supply.png)

## Onshape

01 is an assembly tab beside the original 00 in Main. Its five superseded instances are suppressed in the 30 Legacy folder. The other printer groups remain linked to the source document. The 70 folder holds the imported subassemblies, the shared Part Studio and the native 71B inspection assembly. The raw STEP files are under 99. The top-level changer is locked at a parked pose. The imported geometry has no powered kinematic mates. The separate movie illustrates the motion with a shortened common hose.

- [71 Receiver](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/d61bf983364a2635ca5763f2) carries both latches, the six roller seats, common drive and 71C sprung key. 71C replaces the early solid key, which remains suppressed.
- [71A Split cone F](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/40e6edc5b374bf8ebd214d6d) contains a hollow rear Y, two curved outlets and four insert references. Fit the two M3 fasteners on each side from the rear before mounting the receiver on the carriage.
- [72 Cartridge](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/724529dcda1eaabc73ee000c) is reused five times. Its upper adapter loads the 65 mm HC4 pressure assembly. The fan and loom supports attach above the sensing joint. Keep the sensor loop compliant.
- 73 and 74 separate the stationary lift from the moving rack. 75 contains the ten overhead lines, 76 contains the CPAP hose, sleeve, clips and service loom, and [77 Harness](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/22e018499428afec25652da3) contains the fixed routes. The 77A endcaps replace four suppressed originals. No edits were made to the printer's original 60 harness.

The [consolidated retrofit STEP](01%20ALPS%20F%20-%20verified%20layout.step) contains the 1,024 active changer and wiring solids after both corrections, in printer coordinates. It reopened as a valid compound. The existing printer is in the Onshape assembly. The web-view meshes and animation show the same exterior layout, omit small internal updates, and use a level bed where illustrated. CAD distances are in millimetres. X is right, Y is rear and Z is up. The nozzle tip is at (−195, 153.251, −215.45) in the installed pose. The 10 mm drop from the old 00 tip is deliberate. Re-establish machine limits and offsets before any powered tests.

## Cooling decision

![Released and seated head](Head%20and%20cooling.png)

[Melt3D's conical duct](https://melt3d.eu/#product) uses an extended nozzle and slim heat block. The HC4 retains its supplied nozzle and sock. A full annulus would block the cartridge's horizontal path. The two open arcs stay on the carriage. The controller, PTFE tube, heatsink fan, heater and PT1000 remain attached to each cartridge. [Bondtech INDX](https://github.com/BondtechAB/INDX#dock-design) informed the repeatable coupling. [Bambu Swaptek](https://blog.bambulab.com/swaptek-system-how-does-it-work/) and [CxChanger](https://github.com/cx330-TXY/CxChanger/blob/main/EN-translation/README-EN.md) informed parked heating and filament retention.

The all-direction contact angle is **30.69°** by the project's 0.75 mm rim rule and **28.67°** with a 0.20 mm gap under the nozzle axis including the nozzle flat. The HC4 tip now sets the latter limit. The old V9 side pair gave 24.85° and 24.60° respectively. Contact angles are local geometry limits. They do not establish allowable machine tilt.

| OpenFOAM comparison | V9 | F, installed | J, wider |
|---|---:|---:|---:|
| Level, 110 L/min, ring mean in m/s | 8.58 | 10.32 | 9.59 |
| Level, 110 L/min, weakest sector in m/s | 6.05 | 7.49 | 6.24 |
| Branch total pressure at 110 L/min in Pa | 245 | 478 | 335 |
| Level, approximately 245 Pa, mean in m/s | 8.58 | 7.24 | 8.12 |
| 20° cross-slope, 110 L/min, mean in m/s | 7.37 | 9.89 | 8.69 |
| 20° cross-slope, 110 L/min, branch pressure in Pa | 280 | 533 | 365 |

At matching flow F raised the weakest level sector by about 24% but required about 95% more pressure at the branches. The isolated Y lost about 53 Pa and split 55.28 / 54.71 L/min at 110 L/min. Neither bench airflow nor polymer cooling is proven. The fork and branches were solved separately. Do not assume the blower can deliver the specified flow through the whole system.

![Cross-slope air speed](Sloped%20surface/20%20degree%20comparison.png)

The [inclined-plane test](Sloped%20surface/Tilt%20results.csv) used five additional steady OpenFOAM v1912 k–ω SST solves with the HC4 and sock. The plane rises at 20° toward +X, with a 0.20 mm vertical gap at the nozzle axis. The grid follows the plane and tapers back to vertical alignment at Z26. The 2–4 mm sampling annulus is in plane coordinates, 0.55 mm normal to the surface. RefV9 and RefF are level controls on this grid. Final mean speeds were 8.20 and 10.53 m/s respectively. Use the paired controls for the effect of tilt. All five meshes passed checkMesh. At iterations 120 and 160 the weakest inclined F sector changed from 7.25 to 8.67 m/s. Treat its sector values as directional estimates. Stepped mesh sensitivity, one slope direction, incomplete convergence and absence of a fan curve, leakage, heat transfer and deposited plastic limit the conclusions.

## Fit and functional tests

- In the parked pose, Onshape reported no cross-group interferences among the twelve changer groups. The three linked head groups also passed after 71C. In 01 the original motor cable caps met three Z motor shells and A32 met the Bay L lead. The new 77A runs end 0.102 mm short of those reference faces. Fresh top-level comparisons of the changer to chassis and tilted bed then returned no interferences. Separate checks against cooling, deck, skirts, display, bay, RS25 and IEC returned no interferences with the changer. Standard content was excluded. This does not clear all existing printer hardware. A broader check found unrelated legacy IEC and bay contacts and warned its result could be incomplete. The force-ring vendor model and insert references also contain internal fits.
- The F duct cleared the HC4 by 6.68 mm, the complete cartridge by 4.12 mm and the closest fixed idler retainer by 1.42 mm near the travel edge. The loaded rack passed 199 test heights with 1.50 mm minimum frame clearance. There were 359 centre transfer positions, 121 grid positions and 246 additional edge samples. The fan rocking lands leave only about 0.10 mm. The rear CPAP loop is checked at the installed pose. The full flexible loop, tilted parts and bed at arbitrary poses remain open.
- [Jaw sweep](Latch%20sweep.csv) covers both latches in 0.1° steps to 11.6°. The closest nominal gap at the closed shoulder is just 0.033 mm. Set spring preload and travel stops with the actual parts. The jaws have pivot geometry but still need a synchronized actuator, positive capture sensing and power-loss validation.
- [Key alignment](Axial%20key%20check.csv) shows the first engagement overlap at 4.5° of phase error. The 71C design provides a 2.1 mm setback. The retracted key clears the socket by at least 0.334 mm over the sampled phases. Require positive seating before extrusion. Validate spring force, gear phase acquisition, backlash, wear and feed force. The motor, reduction, bearings, hob geometry and latch actuation remain prototype assumptions.
- Use one shared motor and CPAP feed. Keep the ten-conductor cable allocation per cartridge on a captive tether with a keyed, stationary service plug after the take-up. The board and connector outlines are estimates. A 4.9 mm jacket and bends at the plugs need a cable sample. Provide at least 338 mm of variable line draw plus allowance for an outer lane. The guide ends are open. The external slack mechanism, controller cabinet and safety circuits are not installed in 01.
- Start with one cold station and its neighbour. Verify the frame supports and brake, belt capture, repeated pickups, lead bending and latch retention. Check nozzle wiping and ALPS repeatability before Z homing. Keep independent protection and mechanical support for the existing open magnetic bed seats. Five nominal 60 W heaters alone total 300 W. They exceed the modeled LRS-200-24 capacity. Verify a separate protected supply, interlocks, fan feedback and independent thermal shutdown before preheating. The CAD and simulation are unsuitable as a manufacturing or power-on release.
