# Fit report • Trident 250 BLDC deck

## Live Onshape check

I duplicated [02 Trident 250 – Balanced ducts](https://cad.onshape.com/documents/f688ff33b8678fbfb41f7450/w/d92d8f0d6d461e6ec3d0d715/e/808ec09c92474f1ed2ef4701) to create the [fit-check assembly](https://cad.onshape.com/documents/f688ff33b8678fbfb41f7450/w/d92d8f0d6d461e6ec3d0d715/e/23c834322f5557e6bf6581bd). I hid the original Deck_Panel and 123 PLATE in the copy and inserted the four new parts at the assembly origin. Use the **BLDC deck installed** display state and the Back view. The original assembly and linked subassemblies are unchanged. This is a static comparison assembly. Hidden originals remain in the tree and can affect a BOM. Onshape flags multiple fixed parts because the deck parts are each fixed in place. The copy also inherits broken references, including the old standalone pod.

Onshape's native interference check returned no overlap between the four new sections. The expanded check had **28 selected parts and groups**. It included the four new sections, both side skirts, four 6020 fans, the six-support group, both supplies, WAGO group, Octopus backing, reference SSR, bottom extrusions, three Z motor mounts, both wire covers, four corner housings and the front and rear skirts. The 109 reported interference entries were between existing parts. None named a new deck section. Standard content was excluded from this check.

Existing overlaps included support clips against skirts and extrusions, corner housings against extrusions, WAGOs against their holder and internal parts of the supply reference models. Entries can repeat for the same pair. Some are small or intentional fit contacts. Check the clip engagement and corner fit in particular. I left those parts unchanged.

## Independent geometry check

The complete printer and lower-bay GLB export jobs reported success in Onshape, but the new files did not arrive locally. The separate numerical check, renders and offline viewer use the saved **Trident R2 - Cooling mockup reference.glb**. Its deck and mounting plate were replaced in their registered coordinates. The viewer simplifies surrounding parts for display. The live check above used the current Onshape geometry.

The offline check screened 8,440 remaining body instances by position and local bounds. It included 329 detailed mesh distance tests and volume checks at contacts. The deck had no positive-volume overlap above 0.0002 mm³ with the checked bodies. The 12 seam screw envelopes, inserts and six nuts also cleared adjoining parts. A support pocket and two sets of contact pads changed after the first check.

| Pair or feature | Model result |
|---|---:|
| Pod to nearest side skirt | 1.50 mm |
| Pod to nearest 6020 fan | 13.01 mm |
| Pod to nearest Z motor group | 10.03 mm |
| Pod to nearest deck support | 4.07 mm |
| Deck perimeter to frame | 0.50 mm |
| Six support seats after 0.20 mm local relief | 0.10 mm |
| RS-25 and relay seating faces | About 0.01 mm, effectively contact |

The original support tabs entered the previous 3 mm edge by 0.10 mm. The new 2.8 mm local seats leave the rest of the chamber floor intact. The original small supply and relay references entered their seats by about 0.05 mm. I faced down only those six seating surfaces by 0.06 mm, preserving the 23 equipment features and their hole centres. The remaining hundredths of a millimetre are below typical print resolution. Treat the pads as seating surfaces. The slide-in path, cable routing under load and actual heat exposure are outside this static test.

## Controller uncertainty

The archived 123 POD establishes the 41 × 34 mm centres and the seat height. I retained both, sized the bores for your Voron M3 inserts and checked screw and driver access. The actual controller model was missing. I used a **50 × 42 × 1.6 mm rectangular board** and a **6 mm diameter shaft** centred between the post rows, 45 mm from the chamber face. The assumed shaft runs outward through the skirt honeycomb. This gauge had about 1.25 mm board-to-skirt clearance and 6.28 mm shaft-to-skirt clearance in the saved mesh. The model does not verify the actual knob diameter, shaft length, board components, terminals or wiring. The relay model is also a reference. Check these on the physical hardware.

## Manufacturing checks

The STEP reimported as four valid solids. The four STLs are closed and do not intersect. A curved 3.6 × 1.4 mm strap at a 3.55 mm centreline bend radius cleared all 499 passages separately on the bare deck. Both H2S layouts left all passage cores clear through the checked layers, with roof paths over each. Minimum first-layer bed margins including brim and supports were 7.34 mm with the 8 mm brim and 9.16 mm with the 4 mm brim, excluding printer startup moves.

Bambu Studio 2.9.2.65 returned success with empty plate warning fields. The command-line logs also recorded floating-fill diagnostics, an end-routine T65535 command and a graphics preview initialization error. The projects contain geometry and settings. Re-slice in Bambu Studio and inspect the bridge roofs, support placement and edge clearance. No print or load test has been performed. Check flatness, retention, wiring clearance, shaft access and deflection under representative loads and normal chamber temperature before service.
