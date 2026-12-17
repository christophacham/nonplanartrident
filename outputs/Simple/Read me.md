# V28 · Trident 250 printed slides

[Saved printer](https://cad.onshape.com/documents/f688ff33b8678fbfb41f7450/v/9c18a54382065f60ed079f1a/e/808ec09c92474f1ed2ef4701?showReturnToWorkspaceLink=true) · [Working printer](https://cad.onshape.com/documents/f688ff33b8678fbfb41f7450/w/6c2ce97a617317d6ccb97d73/e/808ec09c92474f1ed2ef4701) · [Bed only](https://cad.onshape.com/documents/f688ff33b8678fbfb41f7450/w/6c2ce97a617317d6ccb97d73/e/aa3d56e50ba097dc2555f24c) · [Earlier V27](https://cad.onshape.com/documents/f688ff33b8678fbfb41f7450/v/6e631db733a241afbecfe86a/e/808ec09c92474f1ed2ef4701)

**Cold fit prototype. Keep the bed independently supported.** The magnet provides preload. A ball can lift out. An independent catch and measured retention, deflection and hot creep tests are needed before powered use. Leave the stock extrusion intact. This design takes the bed directly on the three posts and leaves the stock T-frame out.

![Front left carriage](Front%20slide.png)

## What changed

Each station uses one printed slide and the same two-screw end cap. The ball runs on parallel rods and the magnet slides into the slot beneath them. The cap retains both rods and the magnet. The earlier tray, end bridges and pivot rails are gone. Moving the rail block and lead nut down relative to the ball brings the support into the arm itself, eliminating the thin offset neck. The root is 36 mm deep, matching the depth of the official R2 printed carriage body. The rod bed stays 30 mm wide. The front bodies are about 135 cm³ each and the rear 133 cm³ before infill. This is about 47% less total solid volume than V27's three large arms.

## Try one end first

1. Print one optional cap gauge and one end cap in millimetres. The gauge is a short cut through the tip, open at the back. It checks rod entry, insert fit, the cap and the 10.7 × 3.4 mm magnet passage. Keep supports out of the internal passages. Verify that your printer can bridge the channel. Use the intended material and layer settings. The STLs are dimensional trial parts.
2. Measure the actual Ø3 mm rods. Check each through the gauge. Check that the cap key fits with no force. The two outer insert pockets are Ø4.10 × 7 mm for nominal 5.7 mm M3 inserts. Compare with your actual inserts. Install inserts before any magnet. Try the two M3 × 8 button heads. The longer slide grooves have 3.10 mm nominal diameter at the seats. Check the closed ends for sag and binding.
3. For a complete slide fit, use one rear body and the tested cap. Feed the rods and bar from the cap end. The CAD assumes two 110 mm rods 10 mm apart and an 80 × 10 × 3 mm bar magnetized through its thickness. The bevel belongs on the rod side. The slot leaves up to 0.4 mm thickness play, corresponding to 2.65–3.05 mm nominal magnet-to-ball separation. Check for rattle. The cap cannot hold the ball down.
4. Check the real Z hardware against the STEP before building all three. The existing Onshape printer has earlier Z interfaces despite its R2 name. This design uses the existing guide and nut locations. The official R2 carriages are a mechanical benchmark only. Check 15 × 16 mm block holes, four flange screws on a roughly 16.26 mm pitch circle, screw length, tool access, T8 nut orientation and motor clearances. Try the rear block screws with the nut removed. The rear access recess is tight. Verify the bed cable anchor, strain relief, protective earth and thermal protection separately.
5. The ball and post in the assembly are reference shapes. Nominal Ø12 mm steel ball, flat 5 mm above centre, 7 mm blind bore, 6.7 mm M5 stud and Ø10 × 32.1 mm post body with M3 at the top. Measure available thread depths and the ball flat before choosing a post. Keep the centre 37.1 mm below the bed underside. A shallower thread can bottom out. The three stock holes are 240 mm apart at the front with the third 205 mm back and centred.

## What the stiffness comparison says

30 N vertically on one printed carriage at a time. Same ideal solid ASA, same nominal 2 mm maximum mesh size. Values are vertical movement at the load and volume-weighted 99.9th percentile von Mises stress. They describe the printed body alone. See **Comparison.csv** for local peaks and additional positions.

| Body | Front movement | Rear movement | Front stress | Rear stress |
| --- | ---: | ---: | ---: | ---: |
| Official R2 | 0.015 mm | 0.049 mm | 0.79 MPa | 2.01 MPa |
| Early magnetic slides at level | 0.473 mm | 0.627 mm | 3.86 MPa | 4.39 MPa |
| V28 at level | 0.021 mm | 0.046 mm | 0.56 MPa | 0.83 MPa |
| V28 near full inward travel | 0.056 mm | 0.103 mm | 0.74 MPa | 1.16 MPa |

The reference is the left and rear carriage from the local [Voron Trident VTr2-20260624 STEP](https://github.com/VoronDesign/Voron-Trident/tree/VTr2-20260624/CAD). The front reference uses the left side. Both V28 fronts were solved separately. Inward positions are the peak compression stations of the earlier full-tilt case, about 28.0 and 27.5 mm. The reference has a shorter load path. Matching the strength of real printed parts still requires testing.

![Carriage stress](Stress.png)

The local Gmsh and scikit-fem linear elastic calculations use first order tetrahedra, E = 1.8 GPa and Poisson ratio 0.35. Rail and nut seating regions are fixed. R2 is loaded on the annular bed pivot seat. V28 is loaded on two 10 mm long rod seat patches. The R2 1.5 mm mesh gave 0.015 and 0.051 mm. The force distribution and mounting details differ. The largest local V28 stresses at full inward travel occur near the nut seat edges. Mesh peaks depend on the restraint. Models omit infill, layer weakness, real contact, friction, insert pullout, screw compliance, hot deformation at 70 °C, acceleration and fatigue. No failure load is established.

## Motion and load limits

The Onshape model is a grouped, static 15° pose at heading 330°. The pose group references the frame. Onshape still displays a degrees-of-freedom indicator on the inserted assembly. The motion video was computed separately. The two alternative STEP views are level and 30° rear low. All three files reopened as valid 109-solid assemblies.

At this pose Onshape listed Z-block/rail and T8 nut/leadscrew overlaps at the sliding and threaded interfaces. Check the real parts. The model also has pre-existing frame/gantry contacts and panel and skirt reference indicators. No new printed slide appeared in the reported interference pairs. The separate local check sampled level plus 1–30° in 1° steps at 5° heading increments, 2,161 poses at a fixed central height. It checked the moving bed, posts and balls against the mounts, plus selected frame, cooling and screw geometry. The nominal minimum sampled gaps at 30° were 1.79 mm from the plate stack to a front slide, 0.90 mm from a post to a side wall and 0.95 mm under a ball to the printed floor. Rod contact was excluded. Nozzle motion, the print, cables, tolerances, deflection and the rest of the Z stroke are outside this sweep. The estimated level height is about 165 mm before margins. The 200 mm block is a virtual comparison only.

**The 18 kg case is still unsuitable for full tilt.** Reusing the V21 static geometry with an assumed 2 kg bed and 18 kg centred 200 mm tall block, peak downward reactions at 30° are about 131 N front and 156 N rear at different headings. Linear compression-only projections are 0.25 mm front and 0.54 mm rear. In another direction a front ball would require 16.5 N downward retention. The earlier ideal magnet estimate was about 1 N at 70 °C with a 2.9 mm gap. This is unmeasured and the V28 gap can be larger. Test on a guarded, supported fixture, starting unloaded. Measure pull-off and drag across the travel and inspect the nut seat for movement and cracking.
