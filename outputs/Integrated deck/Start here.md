# Trident 250  /  Integrated electronics deck

[Open the new Onshape Part Studio](https://cad.onshape.com/documents/f688ff33b8678fbfb41f7450/w/d92d8f0d6d461e6ec3d0d715/e/fa0f89889278872e4988a5d9) · [Compare with the original printer](https://cad.onshape.com/documents/f688ff33b8678fbfb41f7450/w/d92d8f0d6d461e6ec3d0d715/e/808ec09c92474f1ed2ef4701)

The four prints together replace the entire opaque Deck_Panel and 123 PLATE carrier. Each section includes its share of the chamber floor and electronics mounting features. Leave out the previous mounting plate, solid deck sheet and glue gauges when evaluating this replacement. The bottom service cover, skirts and surrounding frame remain separate. The original printer assembly is unchanged. The Part Studio contains imported solids in the assembly coordinates.

![Deck and exploded view](Integrated%20deck.png)

## Print the sample joint first

Open **Integrated deck - H2S.3mf** as a Bambu Studio project. Plate 1 is a small cutout of the real centre joint, including one tie loop. Use your intended ASA and fasteners. Remove support from the flat ledge. The ledge should seat without forcing, both faces should lie flat and the screw head should sit flush or slightly recessed on the chamber side. Check that the nut seats, the screw catches its full thread and the end clears the wiring. If the joint rocks, leaves a step or cracks during tightening, resolve that before printing the big pieces.

| H2S plate | Contents | ASA estimate | Total time estimate |
|---|---|---:|---:|
| 1 | Optional joint sample, two pieces | 9 g | 40 min |
| 2 | 01 Controller and 04 Rear corner | 217 g | 7 h 21 min |
| 3 | 02 Power and 03 Front corner | 307 g | 10 h 46 min |

The project uses a 0.4 mm nozzle, 0.20 mm layers, four walls, five top and bottom layers, 22% gyroid, a 4 mm outer brim and build-plate supports for the joint ledges. All four prints use filament 1. The exploded colours identify parts. Each STL is in mm with the chamber side down. The largest piece is 327.875 × 195.835 × 43 mm in its print orientation. On the [H2S build area](https://blog.bambulab.com/h2s-the-ultimate-single-nozzle-3d-printer-now-bigger-than-ever/), the narrowest first-layer margin in the slice was about 2.5 mm to the extrusion centreline. Recheck this if you increase the brim or change settings.

## Assemble before fitting electronics

![Joint locations and order](Assembly%20guide.png)

Use **12 M3 × 8 mm, 90° countersunk screws and 12 standard M3 hex nuts** as the trial joint hardware. This excludes the existing component and frame hardware. The nominal lap is 14 mm wide with 0.25 mm side clearance, 4 mm per layer, Ø3.5 mm through-holes, Ø7 mm countersinks and 5.8 mm across-flats nut pockets 2.6 mm deep. The mating faces contact at 4 mm from the chamber face. Check your actual hardware against the sample. Reference sizes come from [Böllhoff ISO 10642](https://eshop.boellhoff.de/out/media/pdf/ISO_10642_Stahl_10.9___en.pdf#page=1) and the [ISO 4032 nut table](https://me.emu.edu.tr/en/Documents/MECT411_Fall%202015-2016_Design%20and%20Development%20of%20CIRCULAR-ASRS.pdf#page=45).

1. Dry-fit on a flat bench with the centre rear motor cutout away from you. Place 01 first, then 03 over its front lip. Seat 02 over both centre lips and place 04 across its rear lip.
2. Start every fastener loosely, with screw heads on the chamber side and nuts in the electronics-side pockets. Check the 369 × 369 mm outside dimensions and flatness before gently tightening. Check all the seams and the stepped edges at the original deck supports.
3. Test the empty deck in the frame first. Check motor and wire-cover clearance, retention at every support, undertray clearance, plugs, access to the power-supply screws, cable bends and the full bed-motion envelope. Confirm the relay against the real part. The Onshape assembly identifies its model as a reference.
4. Check deflection and creep with representative dummy loads in a supported, unpowered setup, including expected chamber temperatures. A joint coupon tests local fit only. Keep the existing deck until the replacement passes those checks.

## What was checked

The original 369 × 369 × 3 mm contour and 5 mm raised mounting area were taken from the two Onshape parts in their installed positions. The electronics side has 132 rounded hexagonal recesses, 5 mm deep, generally 18.9 mm across flats on a 22.5 mm pitch. The 3 mm floor remains behind the pockets. The stepped joints, original edge notches and fastener openings mean the assembly is not airtight. Five cable-tie bridges replace the original field of small loops. The centre is open for routing and has no snap-on duct lid.

The exported STEP reopened with four valid solids. All six pairwise intersections had zero common solid volume. The 23 original raised mounting features above the carrier face were preserved in a CAD subtraction check, and five tie bridges were added. Nominal screw and nut envelopes fit each joint. The four deck meshes and two sample meshes each have zero open and non-manifold edges. No full electrical, thermal, joint strength or installed printer test has been performed.

Bambu Studio 2.9.2.65 returned success for all three slices with empty plate warnings. Toolpaths included support below the ledges. The command-line log flagged the existing H2S end routine's T65535 filament return command and a graphics preview initialization error. The supplied project is unsliced. Review the supports, first layer and end routine in your own Studio profile before printing. No machine instructions have been sent to a printer.
