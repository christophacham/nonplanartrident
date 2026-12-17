# Passive Crossbow · V24 bench build

[Open tab 39](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/1f16b22564d83a9543df7888) · [Saved V24](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/v/bd733677202390e188fb85ee/e/1f16b22564d83a9543df7888) · [Cycle video](Full%20toolhead.mp4) · [Load checks](Checks/Load%20checks.md)

![Spring setup and exploded anchor](Spring%20assembly.png)

The V24 bench stays in tab 39. The [V26 installation](Main/Read%20me.md) adds the passive dock in 39B to the main printer and suppresses the servo in 36 and its dedicated lead in 37. All new components fit on the frame. Keep the original head, cutter plate, lever, CPAP duct and cable route. V24 uses a reinforced bracket, a stiffer pin socket and 24.04 mm between the two guide screws. The earlier spacing was 12.73 mm. Use the new guide and slide as a pair.

## Buy and print

| Qty | Item | Specification |
|---|---|---|
| 1 | Stainless extension spring | [European Springs ESS 3688, catalogue p. 76](https://www.europeansprings.com/wp-content/uploads/2025/10/The-Spring-Catalogue-No-17.pdf#page=76). 5 mm OD, 0.40 mm wire, 20 mm free length. Verify both real eyes fit a Ø4 mm shoulder. |
| 4 | Identical low-head shoulder screws | [Accu SSHL-M3-6-A2](https://www.accu.co.uk/low-head-socket-shoulder-screws/438499-SSHL-M3-6-A2). Ø4 × 6 mm smooth shoulder, M3 × 4 mm threaded end, Ø6 × 2 mm head, 2 mm hex. Check the threaded length on substitutes. |
| 4 | M3 heat sets | Ø5 × 4 mm, with Ø4.4 × 4.53 mm pilots. One in the fixed bracket, three in the slide. |
| 1 each | Pin hardware | Ø3 × 18 mm smooth steel dowel, M2 × 8 flat-point set screw and M2 heat set Ø3.6 × 3 mm. |
| 2 pairs | 2020 mounting | M3 × 10 button screws and M3 T-nuts for the 6 mm slot. |
| 1 each + 4 | Printed in ASA | Bracket, slide and four identical eye spacers. Each spacer is 2.60 mm thick, Ø6.2 outside and Ø4.3 inside. |

Start with the [fit strip](H2S%20-%2001%20Fit%20coupon.3mf) and the actual hardware. Test the shoulder in the slot, both heat sets and the pin bore. The thin tab has three holes. The left and middle holes reproduce the parked spacing. The left and right holes reproduce the deployed spacing. Use a pair of the shoulder screws as temporary posts to compare the spring by hand. The strip is a spacing gauge only. Do not suspend loads from it. Both eyes must slip over the shoulders, pivot freely, fit between the spacers and stay under the screw heads. Reject a spring that needs its eyes pried open.

Print the [combined plate](H2S%20-%20Complete%20spring%20dock.3mf) or the separate [guide and four spacers](H2S%20-%2002%20Guide%20and%20spacers.3mf) and [slider](H2S%20-%2003%20Slider.3mf). The [individual parts](Parts) have heat-set pilot holes. The large STEP is an assembly reference with occupied insert seats. The coil, two end eyes, screw threads and duct sections are reference geometry.

H2S, 0.4 mm nozzle, ASA slot 1, 0.16 mm layers, five walls and 35% gyroid. The combined plate estimate is 22.65 g and 1 h 57 min. All four editable projects reopened and sliced with return code 0 and empty plate warnings in Bambu Studio 2.9.2.65. Its console flagged T65535 in the end sequence. Confirm the printer profile and retract sequence in Studio. Inspect the supports under the keeper and clear the pad, slot and pin bore. The projects omit printer sounds. No machine G-code is supplied.

## Assemble on the bench

1. Clean all sliding surfaces. Insert one M3 heat set from the spring side of the guide. On the slide, fit two from the slot side and one from the spring side. Keep the inserts square and flush. The guides run on smooth screw shoulders.
2. Fit the M2 heat set before the dowel. A slim tip must reach 8.2 mm through a Ø4.7 mm recess. The pilot is Ø3.2 × 3.43 mm. Set the dowel with 12.45 mm exposed below the nose and secure it with the M2 screw. Check it cannot slip.
3. Slip the red slide under the side keeper. Install the two guide screws with the 2 mm key. The 5.5 mm web has 0.5 mm total nominal axial clearance under a 6 mm shoulder. Check full travel without the spring. The minimum keeper gap is 0.17 mm and the lower stop sits 0.25 mm below nominal deployment.
4. Move the slide to the upper end of the slot so the spring is at its shortest installed length. Put one spacer, one eye and one spacer onto the fixed shoulder screw. Start it by hand, then seat it. Repeat on the moving anchor. Each pair of spacers leaves 0.80 mm along the shoulder for a nominal 0.40 mm wire. The eye must turn freely. Do not clamp the eye. Verify the spring does not rub or climb over the screw heads.
5. Attach to a spare 2020 with the two T-nuts first. Pull the pad from its outer end to check binding. Confirm full return from every part of the track and verify the pin and inserts stay put. Use the force checks before trying the real head.

## Why the pin stays down

The spring pulls up and right. Holding X keeps the existing duct against the pad, so the slide cannot move right as the head travels rearward. At the end of the 10.33 mm trial press, about 7.38 mm of the duct contact line still overlaps the pad. The frame reacts the cut. To release, move forward before moving right. The spring can only raise the pin once the duct moves away.

Double-click **Passive cutter cycle 1** in 39. The motion input uses 0 for entry, 25 for pin down, 50 for full press, 75 for lever release and 100 for return. Use **Hide duct section** for a cutaway. Position 25 is the saved inspection pose.

**Approach from the right only.** Reserve the front-left 16 × 25 mm corner for all motion, including homing and recovery. The rear approach can collide. Loss of power while engaged can leave the pin down. This model does not command the printer. Hand-check the motion before any powered trial. Stop if the duct flexes, the seam catches, the head loses position or the lever fails to return. Keep the servo alternative if the contact force is too high.
