# V25 drive audit · Trident R2 250

[Saved printer](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/v/581268f4d359690614a8ed2c/e/7c2549967772bf2b64bf8297) · [Seated head](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/v/581268f4d359690614a8ed2c/e/6a92aec31fde097169920d68) · [Receiver](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/v/581268f4d359690614a8ed2c/e/d61bf983364a2635ca5763f2) · [Cartridge](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/v/581268f4d359690614a8ed2c/e/724529dcda1eaabc73ee000c)

**Decision. Keep the captive filament path. Do not fabricate the V25 extruder as drawn.** The saved version preserves a packaging model. It has no demonstrated grip on nominal 1.75 mm filament, no specified motor reduction, and no demonstrated torque capacity or transfer reliability. The receiver and cartridge remain provisional. The inspection below uses the local STEP files used to build 71, 71C and 72, with no changes to the saved assembly.

![Motor and drive train in exploded view](01%20Exploded%20drive.png)

The black block on the right reserves space for a motor and gearbox. Its output should rotate the sleeve and gold key. The key enters the gold socket on the removable tool. That socket must turn the primary feed shaft. The two brass-coloured gears should turn the wheels in opposite directions and drive the teal filament down the centre. The housing and board are omitted here. The teal strand is a 1.75 mm diameter reference added for the audit.

## What the geometry says

| Item | Measured or calculated | Consequence |
|---|---|---|
| Motor and reduction | Motor envelope 34 × 34 × 18.5 mm. Reserved gearbox 30 × 33 × 6.5 mm. | The illustrative rear drive disc ends 0.15 mm short of the motor body. No motor output shaft, gears or spline design completes this path. |
| Cartridge wheel axes | X ±5 mm, Z 87 mm, parallel to Y. Roller outside diameter 8.23 mm. | A centred 1.75 mm ideal strand clears both smooth surfaces by 0.010 mm each. No preload or patterned bite is defined. |
| Fastening | Two round Ø3.92 shafts, round wheel and gear bores. Socket has only flat end contact with the primary shaft. | No positive torque lock is specified. A coincident CAD face does not provide a torque rating. |
| Timing gears | Two stylized 16-tooth envelopes, 10 mm shaft spacing. | Imposed counter-rotation through a tooth pitch in 451 steps showed a minimum 0.105 mm gap. It checks for collision, not transmission. The phase scan found roughly 3.13–3.99° of total idler freedom before flank contact. These profiles are unsuitable as cutter data. |
| Guide | The wheel cavity crosses the strand at Z 81.1–92.9 mm. | The lower housing guide starts 5.9 mm below the grip centre. The wheels constrain part of this space. Bring the guided path closer for flexible filament. |
| Axial key | Spring travel tested geometrically to 2.1 mm. The seated reach inside the female socket is 1.77 mm including a 0.41 mm lead-in. | The 0.334 mm retracted gap covers the sampled rotation. It says nothing about spring force, contact stress or successful acquisition under load. |
| Angular play | Across-corner sizes are 8.55 mm on the male, 8.72 mm in its guide and 8.90 mm in the socket. | About 2.04° + 4.35° of one-way angular clearance. Up to 12.78° total when reversing both clearances. |

![Key seated in a cutaway](03%20Engaged%20key.png)

![Key after a 2.1 mm axial retreat](04%20Retracted%20key.png)

For ideal concentric regular hexagons, first flank contact in degrees is 30° − acos[(female diameter / male diameter) × cos(30°)]. The full reversal estimate uses twice the sum of the two half-angles. The STEP solid intersections start between 2.026° and 2.046° for the guide and between 4.343° and 4.363° for the socket. The equivalent arc at 4.115 mm nominal roller radius is about 0.92 mm. This is a worst-case geometric estimate assuming free clearance and a locked shaft train. It is not measured filament displacement. The drive gears, elastic twist and filament compliance are additional variables. Axial spring preload by itself does not eliminate circumferential play in the straight hex flanks.

[Flank check](V25%20hex%20flank%20check.csv) · [Axial approach](Axial%20key%20check.csv) · [Rotation sweep](16T%20rotation%20sweep.csv) · [Idler play](Twin%20gear%20phase%20play.csv)

## A closed cartridge built around purchased internals

1. Start with one matched [Bondtech 1.75/5.0 gear pair](https://www.bondtech.se/product/drivegear-kits/) or one [EXT-KIT-86 donor](https://www.bondtech.se/product/bmg-internals-set-for-sherpa-mini/). The latter adds a shaft assembly, two 5 × 8 × 2.5 bearings, a tensioner and hardware. Check that the particular revision matches the physical sample. Avoid buying five sets now.
2. Fix the filament axis first, directly above the HC4. Align the grooves to it. Use a 5 mm primary shaft supported on both sides and a flat for the set screw. For the axial-coupling trial, machine the socket and shaft as one flanged part or use an independently tested positive connection. Allow bearing retention and set-screw access. The stock geared shaft in the donor kit is only useful if the large gear remains in the system.
3. Put the secondary hob on its 3 × 20 mm pin and two needle bearings in a small pivoting arm. Add an adjustable spring, a closure stop and a service release. The arm remains under tension during automatic changes. Check that the gears stay in mesh over its entire adjustment range. Keep the filament captured with independent inlet and outlet guides, with no rigid load path across ALPS.
4. Rework the upper housing and the carriage drive axis together. In the [Sherpa Mini Release 2 rev 1 reference STEP](https://github.com/Annex-Engineering/Sherpa_Mini-Extruder/blob/e95e98dcb83f523c33f022acfd5be4893082ae3c/CAD/sherpa_mini_release_2_rev1.STEP), the gear axes are 8.6 mm apart, with gears about 14 mm long. Centring the grooves on the filament moves the axes to about ±4.3 mm. The primary shifts 0.7 mm relative to V25. A trial alignment using this donor's axial layout hit the V25 housing on both sides and the idler pin clipped the spine. The stock arm and tensioner also need more room. These are donor-model dimensions, not an instruction to set a fixed 8.6 mm gap.
5. Test with the motor directly coupled on the bench first. A [10-tooth NEMA 14 and 50-tooth reduction](https://github.com/Annex-Engineering/ANNEX-Printer-Firmware/blob/main/Klipper_and_Klipper_Derivatives/Sherpa_Mini/Klipper_Config_Block.txt) provide a real reference ratio. The stock reduction must be packaged on the carriage for a detachable shaft. Do not assume the V25 space accepts it. With [3.6 mm nominal effective radius](https://github.com/Annex-Engineering/Annex-Engineering.github.io/blob/master/extruder_force.md), 40 mm³/s through 1.75 mm filament requires about 16.63 mm/s feed, 44 rpm at the hob and 221 rpm at a 5:1 motor. A hypothetical 40 N push requires 0.144 N·m at the hob, or 0.036 N·m at 80% transmission efficiency before margin. Measure actual force and check running torque at speed.
6. Add the disconnect only after grip is repeatable. Try a torsionally preloaded coupling or a guided, spring-loaded dog with a separate positive engagement sensor. Keep the cartridge latched and the dock providing support while seeking engagement. Eliminate free play at the sliding guide. A sensor for the tool latch alone cannot confirm input coupling. Bench-test the phase search, partial seat and jam responses before any automatic transfer.

## Practical gates for one prototype

| Check | Suggested acceptance criterion |
|---|---|
| Grip, initially without a hotend | Command repeated 100 mm feeds at several rates, check marked length against an encoder or ruler, inspect for damage and repeat on multiple filament diameters. |
| Lost motion | Measure at the shaft and strand under bidirectional load. Compare rigid drive against the detachable coupling. A proposed target of less than 0.05 mm additional reversal loss is an engineering goal, not an industry limit. |
| Docking | First sweep 0–60° initial hex phase, including offsets near the edges of engagement. Block the key on purpose and verify that the tool remains supported and feeding is inhibited. Then record at least 1,000 randomized cold pickups, missed captures and false-positive locks separately. |
| Loaded feeding | Measure the force needed at the target flow with the actual filament and HC4. Observe whether it slips, separates the seat or shifts nozzle height. Keep ALPS disarmed during feeding. Recheck probe bias, return to zero and repeatability after each swap series. |
| Endurance | Even 1,000 independent identical trials with zero failures yield a one-sided 95% upper failure bound of about 0.30% per change. Exercise wear, temperature, hose position and tool-to-tool variation before estimating field reliability. |

## Other mechanisms and image sources

- [CxChanger](https://github.com/cx330-TXY/CxChanger/blob/f5e88ce87f0204d034d888ffd2aa6d259816f5d3/EN-translation/README-EN.md) uses an HGX drive on the shared head and a 5 × 20 mm dock pin to open the swing arm. The hotend keeps PTFE and wiring. It eliminates a detachable torque path but requires reliable regripping. CAD by cx330-TXY, [GPL-3.0](https://github.com/cx330-TXY/CxChanger/blob/main/LICENSE).
- [Chimera](https://github.com/rilmar/chimera-toolchanger) leaves the HGX V2 gears in the tool and meshes a 17-tooth motor pinion on the carriage. The author reports high-flow unseating and calls it pre-alpha/alpha. Reference CAD by Riley Mahr, [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/).
- Sherpa Mini by [Annex Engineering](https://github.com/Annex-Engineering/Sherpa_Mini-Extruder), [license](https://github.com/Annex-Engineering/ANNEX-Engineering-License-Agreement). Views in the interactive comparison isolate and recolour reference solids and add a filament guide line. The rear shaft-end illustration is an unbuilt proposal. The respective source terms apply to these illustrations. No third-party STEP is redistributed in this review.
