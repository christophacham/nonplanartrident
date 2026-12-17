# Return force and stiffness checks

## Spring

[European Springs catalogue 17, pages 69 and 76](https://www.europeansprings.com/wp-content/uploads/2025/10/The-Spring-Catalogue-No-17.pdf#page=76) lists stainless ESS 3688 with 0.60 N initial tension, 0.089 N/mm rate and 20 mm free length. The catalogue limits are 70 mm extended and 5.1 N under its stated conditions. The supplier calls for derating for high cycle counts or elevated temperatures. Those figures are not a life rating for this dock. Confirm the actual spring's hook geometry, tolerances and cycle rating with the supplier.

The calculations assume the [inside-hook length convention](https://cdn.standards.iteh.ai/samples/78984/1145eb2922a3462bad9537f56933ab2b/ISO-22705-2-2023.pdf#page=10). The two Ø4 mm journals each contribute 2 mm to the inside hook span. For a 45° slide the spring length is the stud spacing plus 4 mm. Force equals 0.60 N plus 0.089 N for every mm above 20 mm. [Full travel table](Spring%20loads.csv).

| Condition | Stud spacing | Working length | Nominal force |
|---|---:|---:|---:|
| Upper stop | 21.21 mm | 25.21 mm | 1.06 N |
| Half drop | 28.99 mm | 32.99 mm | 1.76 N |
| Pin deployed | 36.77 mm | 40.77 mm | 2.45 N |
| Lower stop, extra 0.25 mm | 37.12 mm | 41.12 mm | 2.48 N |

The 11 mm drop produces 15.56 mm of spring travel. Frictionless horizontal force from the spring alone is about 3.46 N at deployment. The actual pad force also depends on gravity, guide friction, duct drag, driving speed and binding. The spring retracts the slide. The toolhead provides cutting motion. A stronger spring increases the side force on the duct.

## Proposed bench acceptance checks

- Measure spring pull with a low-range force gauge using smooth Ø4 mm pins at the two marked spacings. As a first prototype target, look for 0.90–1.25 N parked and 2.05–2.85 N deployed. These are design targets, not supplier tolerances. The eyes must turn freely without touching the posts' threads or the printed arms.
- With the spring removed and the bracket in its installed orientation, pull the loaded slide up along the guide with the gauge at the spring attachment. Record the worst breakaway pull across the stroke, including gravity. Aim for **0.52 N or less**. This corresponds to a 25 g moving mass with 0.17 N downslope weight and about 0.35 N drag. The target gives at least 0.38 N of reserve against the minimum accepted spring force, or roughly 1.7 times the resisting pull. Repeat when warm and after running in. These figures do not cover binding caused by side contact.
- With the spring fitted, use a flat test block on the pad at the real contact point. Check full motion and release without a toolhead. Treat 5 N horizontal as a prototype investigation threshold, not a rated limit for the duct. Fix any sticking before fitting. Watch for first-layer lips, crooked inserts, pinching shoulders and a pad that twists the guide. Do not increase spring stiffness to compensate.
- Check the actual lever force and full cut on a separate bench setup. A 10 N pin load is the working study case only. Reassess if the force is higher. Check return and clearance after interrupted motion. Confirm successful release and no scuffing or insert movement through repeated cycles at chamber temperature. Physical fatigue and reliable cutting are unverified.

## Static structural study

The two printed bodies were tested separately with a linear solid model in Gmsh and scikit-fem. Effective modulus 1,200 MPa and Poisson ratio 0.35 are assumed screening values. No filament-specific strength rating is implied. The slider is held around its two insert seats and receives a 3 N spring pull, 5 N lateral pad load and equivalent force and moment at the pin socket for a transverse force acting at Z 85 mm. The guide uses a fixed mounting face with 3 N spring, 5 N guide load and a reaction on the keeper. These load cases screen bending. They are not a coupled contact solution.

| Assumed transverse pin load | Slide max movement | Pin bore max movement | Bracket max movement | Peak equivalent stress, slide / bracket |
|---|---:|---:|---:|---:|
| 0 N | 0.144 mm | 0.029 mm | 0.013 mm | 3.45 / 0.90 MPa |
| 10 N | 0.238 mm | 0.163 mm | 0.150 mm | 5.42 / 7.75 MPa |
| 20 N | 0.344 mm | 0.297 mm | 0.301 mm | 10.84 / 15.78 MPa |

The initial and ribbed slides gave 0.292 mm and 0.152 mm pin-seat movement at the same coarse mesh setting and 10 N. The final, finer mesh gave 0.163 mm. The bracket displacement changed from 0.134 mm to 0.150 mm when refined. Local peak stresses depend on the mesh and constraints. These estimates omit layer bonding, thermal creep, fit, support contact, thread pullout, duct deformation and variable spring load. Do not add the two independently estimated displacements or treat the 20 N case as a proof rating.

## Fit and motion

The guide screws are spaced 24.04 mm apart to resist twisting from an off-center push. The [igus linear-bearing design note](https://toolbox.igus.com/wp-content/uploads/2023/08/the-2-1-rule-and-how-to-define-fixed-floating-bearings.pdf#page=1) explains why increasing guide span matters. The wider span reduces the tendency to bind, but dry friction still needs measuring.

The rigid-head study found no unintended overlaps at 85 approach and 79 cutting positions. With X held, a 0.1 mm attempted lift along the diagonal would intersect the duct throughout the press. The flat face retains 7.38 mm of overlap at full stroke. Slot clearance and bending allow some real motion. The 221-position guide check found intended contact at the top stop. The coil body cleared the moving parts by about 0.50 mm at parked, intermediate and deployed positions. The minimum modeled clearance outside the reserved corner is about 0.61 mm. The edge CSV includes deliberately rejected rear approaches.

Run elastic.py from this folder with arguments loaded 0.92 or guide 1.04. Inputs are the enclosed STEP solids. The script uses Gmsh, NumPy, SciPy, scikit-fem and PyAMG. See the recorded solver output and sweep tables in this folder.
