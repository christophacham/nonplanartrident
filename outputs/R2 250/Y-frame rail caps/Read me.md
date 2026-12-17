# Trident R2 250 · Y-frame with rail caps

**Archived geometry.** [Use the revised forks and carrier](../Y-frame%20structural%20review/Read%20me.md) for the current models in Onshape Main.

[5A Frame](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/88f228a29b50e97f156ab6a0) · [5B Working lift](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/c8aeb0b5a82be3805103456d) · [5C Exploded](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/a6b0c94175e9e08b0afade9a) · [5D Pose source](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/bef31f38c049d4ca58d1b858) · [5E Guide](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/0d7e933951bf927b985cabbd)

[Print six](Parts/02%20Rail%20stop%20-%20print%206.stl) · [Inspect one arm](CAD/Front%20right%20-%20rail%20stops.step) · [BOM](Frame%20and%20lift%20BOM.csv) · [Guide and full-size templates](5E%20Y-frame%20-%20cut%20and%20layout%20guide.pdf)

![One cap at each end of the MGN12 guide](Views/Rail%20caps.png)

Each stop uses one printed cap, one M3 × 8 button-head screw and one R2 slot-6 M3 nut. The cap fits either end. The notch faces the rail. Print the flat face down with the screw recess facing up. Use the 18 × 10.3 × 5.25 mm part supplied here for MGN12. The R2 Z stop was the reference for the layout.

## Placement

Use the same extrusion cuts, bed mounts, hub, joints and 100 mm MGN12C rails. Remove the former side angles, coupling nuts and their hardware. Keep the independent cable stay screws and 9 mm spacers.

Measure inward from the outer square-cut extrusion end. Align each rail with the bottom slot. The four rail screws remain recessed. The cap screws use the same extrusion slot just beyond the rail.

| Arm | Rail starts at | Cap screw centres | Change from side brackets |
| --- | --- | --- | --- |
| Both front arms | 9.45 mm | 5.05 and 113.85 mm | Slide each rail 4 mm toward the hub |
| Rear | 16.00 mm | 11.60 and 120.40 mm | Slide rail 6.5 mm away from the hub |

Point each cap nut's longer end toward the rail and each end rail nut's longer end toward the middle of the rail. This keeps the offset nuts apart. Confirm they seat fully, especially at the inner rear end. Check the M3 × 8 button head sits in the recess and the screw clamps the stop. Aim for 0.15 mm between the rail end and the back of the notch.

## Fit one before making the set

Keep the bed supported and power off. Slide a real MGN12C carriage gently to each stop, checking that both tabs retain it before it leaves the guide. The printed cap touches the carriage end. Check seal shape, contact, fastener clearance and resistance to sliding or twisting. Nominal rail past the block at contact is only 0.66 mm on the reference geometry. A longer block or different end cap can change this. Keep the stops out of normal travel. They are for handling and passive retention, with no powered impact rating.

The [motion check](CAD/End%20stop%20travel.csv) sampled level plus every degree of tilt through 30° at 360 headings with zero centre lift. The smallest calculated gap was 1.85 mm, on the rear arm. None of the 15 screened collision groups reported interference. This is a geometry check. It excludes physical tolerances, cable flex, printed strength, nozzle, printed object and full machine travel. See [contact dimensions](CAD/Stop%20contact.csv) for all six stops.

The local 5B STEP starts level. 5D poses the complete lift in Onshape. The separate 20° STEP is a fixed view. The Python sources extend the sibling Y-frame, Hybrid V4 and Hybrid V2 scripts and require their original CadQuery environment, project references and BREP cache. The STEP, STL, guide and BOM are standalone.
