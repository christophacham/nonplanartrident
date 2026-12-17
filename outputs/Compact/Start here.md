# Trident 250 | Narrow carriage concept

**Do not put a live load on this prototype.** This is a shape and stiffness comparison. The remaining deflection is too large for accurate printing. No strength rating or tested build is implied.

## What to open

* Rear compact - slide concept.step is a local-coordinate fit model with the existing two Ø3 mm rods and bridges, their screws and inserts, the 80 × 10 × 3 mm magnet, and the proposed spacer and pin envelope. The shank is shown without a lock. It needs a positive locking detail. The top bridges and the rod seat dimensions are unchanged.
* The three individual carriage STEP solids use the original local slide coordinates. The axis along the slide points inward. The level ball centre is the origin. These are alternatives to the original parts in the CAD folder. No production assembly has been replaced.
* Stress-36kg.png and Stress-18kg.png show the current and proposed rear parts on the same 0–50 MPa scale. In Rear-load-ramp.mp4 the nodes move with the linear static displacement field at a scale of 1. The displayed progression is a load ramp at a fixed 30° rear-low pose. The real part could yield or crack before it reaches the displayed displacement.
* Comparison.csv covers all three supports, each at its own maximum compression heading, first with 18 kg and then with 36 kg on a 2 kg bed. The peak values for different supports occur at different headings. The file lists the ideal metal modulus comparison separately. It does not represent a metal or hybrid design test.

## Geometry

The slide is 30 mm wide, unchanged in plan. Its section under the ball grows from 11.7 to 26 mm. The floor moves down 14.3 mm from the old plastic and 10.15 mm from the lowest heads of the old magnet tray screws. It tapers back to the old depth at the free end. The rear has twin side ribs around the lead-screw nut, reaching 31 mm across at the rib pair. The overall width of the back of the mount grows 0.3 mm. The front arms have offset reinforcement and a relief for the motor. The new bodies contain roughly 124–127 cm³ of solid geometry each. The old ones contained 65–70 cm³ each before the separate tray. Actual print mass depends on the slicer.

The magnet enters through a 10.7 × 3.4 mm tunnel at the inward end. This eliminates the six underside insert holes near the highly stressed section. Use the included 16.2 × 10.1 × 3 mm spacer for the concept. The outer bore is Ø3.3 mm with an illustrative Ø3 × 30 mm pin. Design and verify positive retention for that pin before considering use. The magnet gap can increase from 2.65 mm to 3.05 mm without shimming. Magnet strength was not tested here. This changes the tray layout and does not provide ball capture or fall protection.

## Where to inspect

A. The shoulder entering the fixed nut seat. The original model stores about 47% of its elastic strain energy in the mounting end (x ≤ −48 mm). This includes constraint effects.

B. The ends of the rod grooves near the elbow. The band from x = −48 to −20 mm stores about 33% of the energy. The highest tensile stresses in this vicinity are at the groove termination. Layer orientation and local toolpath seams matter here.

C. The underside, near the first pair of old insert holes. The thin ligaments on each side of the magnet pocket are vulnerable to local bending. The new beam removes those holes. The remaining stress moves toward the nut mounting features. Mesh-sensitive peaks on the proposed fronts still reach roughly 66–79 MPa in the 36 kg case. A red zone indicates a candidate for inspection. This linear model cannot locate a first crack with certainty.

## Analysis and limits

The same independent Gmsh and scikit-fem linear tetrahedral procedure is used on both geometries, with a nominal 2 mm maximum mesh length, solid isotropic ASA at E = 1.8 GPa and Poisson ratio 0.35, fixed nodes on rail and nut seating regions and two vertical rod-seat patches approximately 10 mm long. Results at 30 N scale linearly to each peak load. The rear is loaded 27.465 mm inward and the front arms 27.955 mm. Front baseline values are interpolated between adjacent slide stations. Stress p999 is the volume-weighted 99.9th percentile across the solid. Local peaks depend strongly on fixture and mesh. Values past material yield or at large strain are indicators of inadequate stiffness.

The previous native Onshape 36 kg fixture gave 20.54 mm at the bonded shoe. The independent baseline gives 18.40 mm averaged vertically over the rod seats. These have different restraints, load application and reporting points. Only like-for-like independent results are used for the percentage changes. Refining the proposed rear mesh from 2.7 to 2 mm changed the 36 kg displacement from 5.31 to 5.44 mm. The left and right changed from 4.63 to 4.75 mm and 4.66 to 4.79 mm.

The revised solids passed a sampled bed, post and ball vs carriage collision check in 2,161 poses and checks against the modelled nut, rail block, bridges and rod hardware. That check does not certify the printer, tool access, hot tolerances, fastener installation, or printability of the tunnel. The FEA omits inserts, tray stiffening, actual rod contact and friction, layers, voids, creep at 70 °C and transient impacts. Test retention and flex in a guarded independent rig. If the 36 kg case is mandatory, take bending through a continuous metal element between the bearing and the rail and nut interfaces. A printed shell can still locate the rods and magnet. The metal load path and its joints require a separate analysis.

The simple stiffness comparison uses 69 GPa for aluminium and identical Poisson ratio and geometry. The idealized material substitution scales deflection by 1.8 / 69. A pair of metal strips bonded to plastic would not achieve that same result by default. See [published aluminium material values](https://www.thyssenkrupp-materials.co.uk/technical-knowledge-hub/density-of-metal) and [Prusament ASA specimen data](https://prusament.com/wp-content/uploads/2022/10/ASA_Prusament_TDS_2022_16_EN.pdf#page=2). Use tested material data in the expected environment before sizing a production part.
