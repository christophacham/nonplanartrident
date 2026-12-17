# MultiHead Zero · Lower mount, forward WAGOs

[Onshape Main bed](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/2f66a79cf1aec021b9964c3c) · [Updated probe source](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/20809fc733de38981c1e8de8) · [H2S project](H2S%20-%20MultiHead%20Zero.3mf)

The measured height from the top of the spring-steel sheet to the top of the ball is **1.0 mm**, down from 16.4 mm originally and 9 mm in the intermediate study. The revised ball centre is 41.6 mm to the right of the G rail centreline and 16.2 mm behind the edge of the sheet. Measure an additional surface coating or sheet separately.

The three unused 221-413 connectors, their carrier, both screws and both nuts moved 80 mm toward the front of the printer. The left two-port bank retains its position and wiring. In tab 20 choose **Mellow - lower mount and forward WAGOs** under Named views.

![The revised assembly from below](Signal.png)

## Fit prototype

The user's Mellow drawing gives the body as 20 × 17.2 × 22 mm with 23 mm above the body, 13 mm between side fasteners and a 16 × 10 mm top pattern. The stated sensor mass is 27.3 g. The model assumes a 10 mm ball, a centred shaft, side holes halfway up the case, a 3.3 mm counterbore depth and an indicative XH exit. Measure the actual unit, recess, seat height and plug before fitting. The assembly uses simplified metal hardware and an installed insert envelope. Verify that the heads seat, screw tips clear the extrusion and the probe cannot move relative to the bed.

| Location | Modelled hardware |
|---|---|
| Rail adapter | Two M3 × 12 socket screws in recessed seats and two M3 2020 slot nuts. Seat the printed keys in the slot. |
| Mellow body | Two M3 × 18 socket screws and two M3 heat-set inserts, 5 mm OD × 4 mm long. The print uses 4.1 mm pilot holes. Check on a coupon with your inserts. |
| Signal stay | One M3 × 10 socket screw, 1 mm washer, M3 slot nut and two 3 mm ties |
| Signal return | Two 2.5 mm bundle wraps, one existing deck restraint HX442 and a two-conductor lead |

## Route review

White MZ1 and black MZ2 run from the normally closed switch, across the stay and through the moving bed sleeve to the fixed bay boot. The controller-side paths in 67 and 68 start at that boot and end at the keyed plug at STOP6. These are consecutive parts of one pair, with no additional connector required at the boot. The front 5 V supply, the existing probe and sensorless XY are unchanged.

The CAD reserves PG14 and GND on the regular BIGTREETECH Octopus V1.1. Verify the board revision, free input, DIAG jumper state, actual header orientation, switch continuity and Klipper configuration on the physical printer. The third position is unused. The purchase shown is the no-plug version, so confirm the mating plug and crimp contacts. No firmware or homing macro has been changed. The route is a geometric study and assumes 1 mm outside diameter per insulated lead. The sleeve is a shared outer envelope, with the inner paths modelled inside it. The space calculation does not approve bundling the signal pair with heater wiring. Have mains isolation, insulation ratings, restraint, protection and motion checked before energising. Do not use CAD distances as wire cut lengths.

## Installation references

Measure along rail G from its front cut end, where it meets crossbar F. The two WAGO M5 × 10 screw centres are 24.59 and 110.59 mm from that end. The Mellow mount uses M3 slot nuts at 169.2 and 192.2 mm. Verify the screw lengths, the insert seating and the working clearance of the plug and leads on the actual parts. The new adapter and signal stay are both in the print project. The spare WAGO holder does not require reprinting. The two forward WAGO STEP files are installed references. In Onshape the source in 28 retains the original datum. Feature 29 applies the 80 mm move once.

## Why one millimetre

![Local side view, normal to the bed rail](Side.png)

The [Trident R2 CAD](https://github.com/VoronDesign/Voron-Trident/tree/VTr2-20260624/CAD) places its stock shaft top at −216.4595 mm and the flex sheet at −216.7500 mm, a nominal 0.2905 mm difference. Its shaft length depends on the installation. [Page 185](https://raw.githubusercontent.com/VoronDesign/Voron-Trident/VTr2-20260624/Manual/Assembly_Manual_Trident.pdf#page=185) requires separation from the bed. The [SexBolt instructions](https://mods.vorondesign.com/mods/hartk1213/Voron2.4_SexBolt_ZEndstop) describe bushing projection above the housing. Neither source gives an installed height for the MultiHead Zero. The target here is based on the [fixed-mount Nudge guidance](https://github.com/zruncho3d/nudge/blob/main/INSTRUCTIONS.md) and the measured nozzle geometry. Confirm free height above the actual coated sheet, switch actuation and tip travel with the actual hardware.

## Clearance and calibration

The measurement from the re-exported spare bank to the nearest part of the Mellow assembly is **27.15 mm**, previously 1.16 mm. The closest gap to the T-joint screw in the level fit study is 2.89 mm. The revised Mellow assembly and the rear arm cleared by at least 2.91 mm across 10,801 sampled orientations, including 7.64 mm in the saved 15° pose. The spare bank stayed at least 12.04 mm clear of the arms in that screen. The [orientation data](Rear%20arm%20gaps.csv) uses conservative bounding volumes for distant parts and a refined mesh check for small gaps. All levers are closed. No full-machine or tolerance certification is implied.

**Keep the bed supported during cold checks.** With the bed level, the ball centre is at (−153.4, 299.0, −282.4) mm in assembly coordinates. The nozzle cannot reach this point at normal Y travel. In the 21° rear-up study at heading 270° the ball centre moves into the reachable area. The rigid toolhead model cleared the bracket and bed for the top and four upper-cap approaches in the local geometry test. Onshape regenerated this pose with 228 parts. The saved 15° display pose remains unchanged. Always return to a single repeatable pose when comparing nozzle offsets. The signal was modelled as a dedicated calibration input. It has not been commissioned as a homing switch. An approach at the ball equator can hit the heater assembly first. Verify switch travel under tilt, true travel limits, cable clearance, the specific nozzle and the real ball diameter. Never use these assembly coordinates as machine commands. Calibration motion and firmware are unchanged.

[Sensor and bracket](Probe.png) · [Underside](Signal.png) · [View along the rail](Rail.png)

The two STL files test-sliced together on the H2S with a 0.4 mm nozzle, 0.20 mm layers, ASA, four walls and 26% gyroid. Bambu Studio estimated 13.58 g and 1 h 06 min 38 s including preparation, with zero supports and no plate warnings. Its parser logged T65535 in the stock AMS unload sequence. The 3MF is editable. Re-slice for the printer before use. No machine toolpath is supplied.

## Geometry test only

The reference nozzle plane was Z −205.449 mm. For a 21° rear-up bed at heading 270°, the ball axis was at X −153.4 and Y 263.20 in CAD. The test used a 24.458 mm centre lift for top contact and 25.108 mm for the side check. The rear carriage reached +68.11 mm within the study’s +90 mm station limit. The test sampled four approaches from 8 mm away to about 3.18 mm from the axis. In that case, contact was on the modelled nozzle tip, near the upper cap. The closest sampled nozzle assembly gap to the sheet was 10.12 mm. The model assumes a rigid 10 mm ball and no switch deflection. Real trigger travel changes these numbers. Keep these geometry checks separate from any operating sequence. Approach with a tilted target can introduce direction-dependent bias, and this test does not demonstrate repeatability or accuracy. Never copy these positions into firmware.

For normal level printing the ball begins at Y 294 mm, behind the sheet edge at Y 282.8. For other nonplanar poses check paths against the whole moving envelope. Only the installed reference tool and the sampled approach pose were checked for tip contact. No extra toolhead, clip, printed-object or full loom sweep is implied.

## Sources and rebuild

The mechanical source is in Source. Rebuild the mount with CadQuery 2.8, NumPy, scipy, trimesh by running `python rebuild.py` inside Source. Only the two STL files are printed. The 29M STEP file is an installation reference in the level datum. The separate signal wraps in that STEP are stationary in the bay.

- [Mellow MultiHead Zero product](https://3dmellow.com/products/mellow-multihead-zero-high-precision-xyz-nozzle-offset-calibration-tool-probe-for-idex-stealthchanger?VariantsId=13205)
- [Manufacturer installation example](https://ueeshop.ly200-cdn.com/u_file/UPBE/UPBE311/2607/28/products/a7e49e1bc5.jpg)
- [Voron R2 bed-frame reference, page 185](https://raw.githubusercontent.com/VoronDesign/Voron-Trident/VTr2-20260624/Manual/Assembly_Manual_Trident.pdf#page=185)
- [Octopus pinout](https://github.com/bigtreetech/BIGTREETECH-OCTOPUS-V1.0/blob/master/Hardware/BIGTREETECH%20Octopus%20-%20PIN.jpg)
- [Octopus V1.1 firmware pin reference](https://github.com/Klipper3d/klipper/blob/master/config/generic-bigtreetech-octopus-v1.1.cfg)


## Wire lengths

| Wire | Sensor and stay | Inside moving envelope at saved pose | Fixed bay | End |
|---|---:|---:|---:|---|
| MZ1 · white | 159.4 mm | 587.9 mm | 332.7 mm | PG14 |
| MZ2 · black | 151.5 mm | 569.0 mm | 313.5 mm | GND |

The 14 mm moving stay boot and 7.2 mm bay boot are additional to the three distances shown. Treat these as routing references only. Both wires are assigned to the NC switch. Verify the contact arrangement on the unit before connecting it.
