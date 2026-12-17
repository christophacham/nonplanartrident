# Trident R2 250 · V32 travel and service loop

[Watch the motion](Reach.mp4) · [Compare the two rear-left shapes](Rear%20left.png) · [Saved assembly](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/v/b61abb5644124f9acc877b36/e/e1fc7d536dc0dd2fdafa8b66)

**Keep the current lengths for the first fit.** Each of the 2,601 nominal 5 mm grid points admits at least one modeled shape with all three lengths held within 0.01 mm of the CAD values. The complete loop has limited clearance near the rear, particularly when moving from right to left. A reliable physical sweep remains unverified.

| Run | Modeled length | Moving portion used here | Endpoints |
|---|---:|---:|---|
| Mellow ribbed CPAP | 706.55 mm | 496.37 mm | Toolhead boot rim to the rear datum. The rest is 9 mm inside the boot and 201.18 mm down to the fixed blower transition. Excludes molded cuff. |
| SHT36 black umbilical | 839.65 mm | 516.47 mm | End of plug boot to the rear datum. The fixed 323.18 mm ends at the cable handoff in the drawing. This excludes any extra controller lead or termination allowance. |
| PTFE, 4 mm outside and 2.5 mm inside | 910 mm | 480.22 mm | Includes 15.30 mm straight at the head. The fixed outside path takes 429.78 mm from the side mouth to Y 399. |

These are centerline measurements of the installed design. The exact supply lengths on the physical printer are unknown. The previous 550 mm moving cable allowance was a build recommendation. This comparison uses only the 516.47 mm modeled in the centered assembly.

## Follow the loop

The video shows one fitted pass with the normal cutter exclusion. The trace goes along the usable edges, around the reserved corner and across both diagonals. The animation uses 460 CAD poses with a second fit between each pair for 919 checks. In this pass the black lead slides 52.2 mm end to end through saddle 3 and the PTFE slides 91.3 mm through guide 1. These figures describe movement relative to a clip. They are not lengths to add. Different approaches change those values.

| Checks on the displayed path | Lowest estimate |
|---|---:|
| Bend radius of CPAP / SHT36 cable / PTFE | 39.2 / 18.3 / 25.9 mm |
| CPAP to cable / CPAP to PTFE / cable to PTFE | 1.04 / 1.33 / 1.19 mm |
| PTFE to frame / clip to frame | 0.24 / 0.25 mm |
| PTFE to assumed flush lid / clip to assumed flush lid | 0.88 / 0.37 mm |

The small numbers identify places to inspect. They are sensitive to tessellation, FDM tolerances, actual hose ribs, clip stiffness and how the real loop settles. Do not rely on these as assembly tolerances.

## Why the return matters

At X 0 Y 235 the solver found a relaxed route approaching along the left side. During a return from the right, another shape folded the CPAP back on itself. Its estimated bend radius dropped from 39.4 to 20.5 mm and the clip fits could no longer be met. This is a failed fit candidate. It does not predict the exact shape of a real hose. The physical loop could shift, pop to a different shape, rub or resist motion.

The initial independent row fits had 161 flagged points, beginning at Y 220. The rear rows were rechecked using a different approach. All nine left-to-right rows from Y 210 to 250 had a clear candidate. On the return, the 5 mm pass flagged 56 samples. At 2.5 mm, 41 of 909 return samples flagged contact. A closer 1.25 mm pass over the last 100 mm of six rows flagged 118 of 486 samples on Y 225, 230 and 235 at X 0–50. Failed candidates include clip fit errors, so the counts are numerical diagnostics and do not estimate the chance of a physical collision. Some approaches also brought the PTFE close to or through the left extrusion. At the opposite end, the successful pass lets the hose move aside around the short toolboard wires near X 195–200, Y 250.

**Cold check.** With power off and the bed supported, mark the lines at the clips. Check that both thin lines slide and the saddles can rotate. Approach the rear left from the front, then from the right, and reverse slowly. Watch for a fold, a clip touching the frame or lid, or a pull at the boot or collet. Stop at resistance. Keep the front-left 16 × 25 mm cutter zone reserved. Do not send the sample positions as motion commands. Keep the current cut lengths until this passes. If the loop binds, check free sliding and clip orientation first.

## Method and data

The assembly provided the body geometry and original datums. The Onshape feed and hose are rigid references, so the moving check ran locally on the V32 geometry. The toolhead and local wires translate in XY, the gantry follows Y and the spool, rear anchors and blower stay fixed. The hose stations are 74.44, 120.44, 166.44, 212.44, 258.42 and 477.37 mm from its boot. The model uses three jointly optimized cubic splines, prescribed end directions, length penalties with arc correction, turning penalties and rotating clip constraints. The cable and PTFE may slide. The film starts with a relaxed fit at the saved head position. Motion direction enters through the previous shape used for the next solve.

Clearance screens compare sampled centerlines with tube radii, clip geometry and neighboring meshes including the upper frame, gantry, head, 39E, upper harness and assumed lid plane. Intended mating ends are omitted. Bounding envelopes simplify the clips and corrugations. The moving-line calculation does not certify belt, nozzle, bed, cutter operation or printer-wide clearances. There is no physical machine control, measured stiffness, friction, pull-out force, inertial load, wear, layer adhesion, reel drag or continuous collision guarantee. No geometry or firmware changed.

All distances are in mm. A negative gap or a 1 in the last column marks a failed candidate. Clip station columns measure from the head toward the rear, with the straight 15.3 mm omitted for PTFE. Distances to remote objects are capped for speed at 7 mm for the lines, 4 mm for clip-to-obstacle checks and 6 mm for guide-to-line checks.

- **Bed grid** combines first fits below Y 210 and the left-to-right rear fits from Y 210. It reports geometric reach by location. Twenty points are within the reserved cutter zone.
- **Perimeter and diagonals** contains the 919 poses and intermediate checks for the film. **Nominal full rectangle** includes the reserved corner purely for service-length analysis.
- **All rows first fits** preserves the original row tests, including infeasible shapes and numerical failures. **Rear rows both directions** preserves the 5 mm outbound and return paths. **Rear return 2.5 mm** and **Rear return 1.25 mm** refine the right-to-left passes.
