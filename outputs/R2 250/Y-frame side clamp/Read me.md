# Trident R2 250 · Y-frame centre clamp

**Prototype B** uses a single machined aluminium hub. A 6 mm web joins three 17 mm deep channels. Each has a drilled datum wall and 0.35 mm nominal relief at the opposite wall. The original six M5 locations stay in place. Each 2020 gains one side-mounted M5 × 12 button, one 1 mm washer and one M5 slot nut. Use the rear extension under the last top washer as the orientation mark. Check actual extrusion tolerances, edge relief, screw engagement and thermal clearance before use.

[Native strength cases in 5K](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/2ae46e7f4ccfd71ca12e2a6e) · [Installed frame in 5A](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/88f228a29b50e97f156ab6a0) · [Adjustable lift in 5B](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/c8aeb0b5a82be3805103456d) · [Wired bed in 5H](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/cf292bfc48266ee7e7ce3427)

![Side screws in place on shortened profiles](Views/Clamp%20assembly.png)

## Files to use

- **Parts/Hub.step** is the part to quote for machining. The DXF in Source is a top projection for alignment only. The flat plate from earlier packages is superseded in this study.
- **5E guide** covers the layout, fastening sequence and tests. Pages 8–11 cover the side clamp. Use **Frame and lift BOM.csv** for the hardware.
- The 5B STEP is level. Feature Studio 5D moves its 256 bodies. The wired view is a separate 650-body static pose with illustrative routing.
- 5J contains comparison fixtures only. The six parts represent two isolated tests in the 5K assembly. The main printer tab 00 is unchanged.

## Inspect the native simulations

In 5K open Simulation and turn on Show results. Choose the named case and let the active result refresh. An inactive case may be marked for recalculation. Select displacement in mm or von Mises stress in psi. Compare the maximum readouts across cases. The legend colours can saturate. Only one pad is loaded per case. The two fixed instances are intentional.

The 6061 fixtures bond the touching contact lands of simplified 20 mm bars. Two front bars form each fixed support. A 10 × 10 mm pad lies at a radius of 100 mm on each rear arm. Pressure 1 loads A and Pressure 2 loads B. All four results are recorded in Simulation/Onshape results.csv and the original screenshots are in Views. The two extra B forces are approximate screening cases. Recalculation with the new hardware gave peak support resultants of 48.8 N and 134.2 N in idealised gravity examples. Internal hub loads depend on the complete frame and print.

At 100 N, B moved 0.03674 mm against 0.697 mm for A. Treat the high peak at the flat plate’s constrained boundary as a warning. It exceeds the linear elastic range. Replacing contact assumptions changes the numerical gain. No test here resolves thread engagement, clamping force, friction, cyclic thermal distortion, slippage or fatigue. No maximum payload has been demonstrated. The material model does not cover printed plastic.

## Independent calculation and verification

Checks contains the two tested hub solids, the bolt-region results, gravity estimates and the travel sweep. A local linear tetrahedral model uses four fixed front bearing regions and a rear force couple plus vertical shear. Reproduce a run with Python, Gmsh, NumPy, SciPy and PyAMG using e.g. `python Source/fea.py hubB 0.95`. It writes a JSON summary and a mesh archive. Other CAD and motion scripts depend on the project's earlier Y-frame, V4 and wiring sources and cached models. Use the exported geometry directly outside this workspace.

The local 0–30° sweep uses integer tilt and heading samples at zero lift. It tests selected rigid-body pairs. Wiring, tools, the print and tolerance stacks need separate physical checks. The predicted uplift at some headings requires positive joint retention. Check for movement or binding under controlled loads with the bed supported and drives isolated. Inspect after heat cycling before increasing operating load.

[Onshape simulation documentation](https://cad.onshape.com/help/Content/Assembly/simulation.htm) · [6061-T6 property reference](https://asm.matweb.com/search/SpecificMaterial.asp?bassnum=MA6061T6)
