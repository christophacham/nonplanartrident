# Trident 250 • Captured pivots • V26

[Full printer in V26](https://cad.onshape.com/documents/f688ff33b8678fbfb41f7450/v/92e2e93c3767a153b468b021/e/808ec09c92474f1ed2ef4701) · [Working branch](https://cad.onshape.com/documents/f688ff33b8678fbfb41f7450/w/6fc3d32d7859c033a206eae6/e/808ec09c92474f1ed2ef4701) · [Bed assembly](https://cad.onshape.com/documents/f688ff33b8678fbfb41f7450/w/6fc3d32d7859c033a206eae6/e/2baf8efb9bf49bfcccc9c911) · [Magnetic branch](https://cad.onshape.com/documents/f688ff33b8678fbfb41f7450/w/24a1ef85684aeb0fec443e3a/e/808ec09c92474f1ed2ef4701)

**Design study only. Do not build or load a running printer from this revision.** The full printer shows a fixed 15° pose with the low side at 330°. The original V25 assembly is preserved on its own branch. The old mount is suppressed in the new full printer. Files in Onshape folder 05 belong to the older magnetic bed. The moving preview in this package comes from the kinematic model. The STEP assemblies are static poses with 123 solids each. The first two use Z up. NP250 is transformed into the existing printer's Onshape coordinates.

## What moves

Each replacement aluminium arm travels on the original Z guide and leadscrew. A split keeper fits over the Ø16 mm ball in its socket. The ball stud bolts to the block of an inverted miniature linear guide. The guide rails move with a 9 mm aluminium triangular carrier under the bed. Retaining the ball and guiding the slide are separate functions. The flexible print sheet still uses the original magnetic sheet.

The initial arm layouts weigh about 243 g per front arm and 239 g at the rear if machined in solid aluminium at 2.7 g/cm³. The carrier is about 267 g. The central plate uses its original three screw locations and 8 mm standoffs. Thermal expansion accommodation and bed flatness at temperature still need design work. The [HevORT ZR V2.6 parts list](https://docs.hevort.com/bom/BOM_ZR_V2.6.htm) informed the joint layout. Dimensions are specific to this Trident. The split sockets are custom parts.

## Pose and travel

X points right, Y rearward, Z up. Zero heading is right-low and 90° is rear-low. Pivot coordinates in the level bed frame are (−110,−80), (110,−80), (0,122) mm. The first two slides point outwards at 232° and −52° and the rear points along +Y. Their axes rotate with the plate. The inverse calculation projects each fixed Z axis back into the pivot plane. A small yaw and lateral translation make all three projected points land on their guides. Script motion.py solves this and returns the rotation, centre position, lift changes and signed block positions. Add the study height of 45 mm to the solved Z coordinates to reproduce the video. These are design coordinates only.

| Mount | Rail length | Travel from level | Minimum rail left beyond a 29.9 mm block |
|---|---:|---:|---:|
| Both fronts | 80 mm | −6.73 to +34.28 mm | 4.32 mm |
| Rear | 95 mm | −21.78 to +31.25 mm | 5.77 mm |

The model uses [HIWIN MGN9C nominal envelope dimensions](https://hiwin.com/wp-content/uploads/2026/08/HIWIN-Linear-Guideway-Catalog-1.pdf#page=91). Verify cut ends and seals, block length and fastener stack against the actual supplier. The rail raceways and bearing blocks are simplified. No independent slide end stops or fallback catch are fitted. Add those before any physical operation. Ø16 ball to Ø16.08 socket gives 0.04 mm nominal radial clearance. The projected Ø5.8 neck at 30° has about 0.60 mm nominal radial clearance to the Ø14.2 keeper aperture at 5.45 mm height. The model omits wear liners and tolerance stack-up. No temperature-dependent fit or lubrication decision has been made.

The unloaded, mid-height mesh sweep sampled level plus 1–30° every 1° and headings every 5°. No intersections appeared in the evaluated pairs across 2,161 poses. These included the carrier/plate/rails against frame and screw envelopes, moving arms against the platform and selected frame geometry, and exposed stud necks, flanges and blocks against the arms. The ball-seat interface and intended rail contacts were excluded. The maximum differential lift was about 132.8 mm. The checks exclude the moving XY gantry, toolhead, printed object, hoses and wiring. Idealized threaded connections include overlapping thread envelopes. The saved study is not a production interference certification.

**Build height is the main constraint.** The original study nozzle plane is about 156.75 mm high. The print face is 56.6 mm above the pivots. Keeping the full Z block length on each existing rail gives a lowest level pivot height near −44.4 mm, so the estimated upper bound for level printing is 144.6 mm before margins. Even ignoring end engagement, the rear nut reaches the motor near −47.7 mm. A 200 mm block is a virtual load case only. Recovering that height requires changes to the vertical stack or travel. Full tilt at print height needs a separate toolpath and frame study.

## Independent static checks

Each load CSV contains 10,801 poses at level and 1° tilt and heading intervals. The print is a centred uniform 200 mm tall test mass with its centre 100 mm above the print face. The moving platform is estimated at 2.6 kg with centre 47 mm above the pivot plane. The arm weights belong to the individual lifts and are excluded from the platform loads. Six force and moment equations solve for a bed-normal and a transverse reaction at each guide, assuming frictionless travel. Force columns describe support forces on the bed. These figures are unmeasured and have no safety factor.

| Print mass | Largest joint resultant | Largest required front downward force, world Z | Front arm peak socket movement | Rear arm peak socket movement |
|---|---:|---:|---:|---:|
| 18 kg | 121.9 N | 21.1 N | 0.0078 mm | 0.0068 mm |
| 36 kg | 233.6 N | 44.3 N | 0.0148 mm | 0.0130 mm |

Peaks need not coincide. The largest cross-guide force is 169.4 N at 36 kg. With the 21 mm offset to the block mounting face this gives a bending moment of about 3.56 N·m at that face. The stud neck, fillets, keeper lips, screw retention, rail moments, carrier flex, drive torque, backdrive and fatigue need independent checks. Verify them in a guarded unpowered fixture with independent support, including the 70 °C condition. Do not treat the payloads as operating limits.

Local Gmsh and scikit-fem linear tetrahedral solves used a nominal 2.1 mm mesh, isotropic aluminium at an assumed E of 69 GPa and Poisson ratio 0.33, and fixed guide and nut contact areas. Three unit-force solutions per arm map each support load to movement at its socket. The equivalent load was spread across the lower spherical seat nodes with zero moment about the ball centre. This approximates the gross bending of the arm, including reversal, and cannot resolve real socket contact or keeper loads. Values exclude all other compliance, play, self-weight, temperature and shock. Do not compare directly to the old solid ASA model with different fixtures and reactions. The text logs include stress estimates at the pose of greatest socket movement. Single-element peaks are mesh sensitive.

## CAD index

Arm0 is front left, Arm1 front right and Arm2 rear. Each arm is one solid in bed coordinates. Make three pairs of keeper halves, three stud plates and three standoffs for a set. The processed solids have no manufacturing allowance or released thread specification. The parts CSV lists conceptual quantities. Each STEP was reimported successfully. The files in the calculations folder are for analysis, with the old magnetic tests kept separate.
