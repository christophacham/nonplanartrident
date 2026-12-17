# Trident R2 250 · Heat-set electronics deck

[Main deck](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/2efc08800fc2ecccfe8eed4b) · [Edit the joint feature in 50A](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/fcf7bb9b6cc40e6528a9fafd) · [Edit the tie bridges in 50B](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/cec95ac05eac4f4a3f6a4e41) · [V19 printer before conversion](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/v/6cd5106938653a0b46ab490b/e/e1fc7d536dc0dd2fdafa8b66)

**02 Power has four integral tie bridges.** A deck that already has all 12 heat-set joints needs only a replacement 02. The parts print in one piece with the bridges. Allow nine M3 inserts for the replacement panel.

![Bridge and simulated 3.6 mm tie](Cable%20bridges.png)

See the [locations on the deck](Locations.png). The two points marked **1** take the left exhaust fan leads. The two marked **2** guide the main bundle between the PSU and Octopus. In the 50 Part Studio, edit **R2 power panel tie bridges 1** to switch either pair independently. The 50B Feature Studio contains their positions and profiles.

Each bridge is 6.8 × 8 mm and rises 5 mm above the deck. Feed the narrow tail through the rounded 4.8 × 2.6 mm opening from the side, then bring it up around the cable bundle. Set the tie heads on the side away from the PSU. Pre-thread the ties before installing the PSU for better access. The small sample is a 14 × 14 mm crop of the rear exhaust bridge. Check fit with the intended tie and look for sag under the roof.

All 12 deck joints take the same Voron M3 heat-set insert. Three rear and three front joints changed. The six center joints, screw positions and cable-tie openings stayed in place.

![V19, Main and a simulated view of the fitted inserts](Deck%20joints.png)

## Choose a print

| Build | H2S project | Estimated ASA and time |
|---|---|---|
| Try one bridge | [Cable tie sample](Test%20a%20cable%20tie.3mf) | 1.3 g · 28 min |
| Upgrade an all-insert deck | [02 Power only](02%20Power%20only%20-%20tie%20bridges.3mf) | 272 g · 10 h 58 min |
| Try the M3 joint | [Two test halves](Test%20the%20M3%20joint.3mf) | 7.5 g · 38 min |
| Upgrade from V19 · reuse 01 and 04 | [02 Power and 03 Front corner](Reprint%20only%20-%2002%20and%2003.3mf) | 314 g · 12 h 37 min |
| New deck · print both plates | [A · 01 and 03](Full%20set%20A%20-%2001%20and%2003.3mf) and [B · 02 and 04](Full%20set%20B%20-%2002%20and%2004.3mf) | 562 g · 22 h 49 min |

Print the upgrade **or** the full set. The optional M3 test uses one extra insert and one screw. Heat-set the insert into B, allow it to cool and screw A to B. Check that the faces close flat and the head sits flush without the insert lifting or spinning.

The projects use the H2S, a 0.4 mm nozzle, textured PEI, 0.20 mm layers, four walls, five top and bottom layers, 22% gyroid, a 4 mm outer brim and support from the plate only. Keep the smooth chamber face down. Confirm the filament and plate before slicing.

## Fit the deck on the bench

1. Remove the ledge supports. Check the [insert map](Insert%20map.png). Brass marks only the 12 panel joints. **02 Power takes nine inserts** along the center and rear. **03 Front corner takes three** across the front. The BLDC board on 01 takes four additional inserts if installed. Frame and equipment hardware is separate.
2. Seat the **Ø5 × 4 mm Voron M3 inserts** from the electronics side, flush with the round pads. Each joint has a Ø4.4 mm pilot 5 mm deep, leaving 1 mm beneath the insert. See the [CNC Kitchen Voron M3 dimensions](https://cnckitchen.com/s/CNCKitchen_Heat-Set-Insert-Dimensions-and-Design-Guidelines.pdf). Let the parts cool.
3. Lay 01 on its smooth face. Fit 03 over the front lip, place 04 at the rear and lower 02 onto the three lips. Support the assembly as you turn it over.
4. Start **12 M3 × 8 mm 90° countersunk screws** from the smooth chamber face. Check that the edges are square, the seams close flat and the heads and tips clear before tightening evenly. Thread any ties that will sit under equipment before mounting the boards.

## Verification

The Onshape exports confirm that only 02 changed in this revision. All four panels are closed solids and all nine insert pilots on 02 remain clear. The [installed STEP](Heat-set%20deck%20-%20installed.step) reproduces the updated deck locally in assembly coordinates. The teal tie and brass inserts in the images illustrate installation.

All 499 original tie passages on the bare deck cleared a 3.6 × 1.4 mm strap. The [map](Locations.png) shows straight access through a 15 × 7 mm window against the modeled equipment. Some other passages need pre-threading. Separate checks on the four new bridges used straight and bent tie tails at a 3.55 mm centerline bend radius. The nearest modeled equipment was the PSU, 2.4 mm from the bent strap on the exhaust side and 9.4 mm on the center side. These are CAD checks of individual straps. The locking heads, full wire bundles, flexibility, thermal behavior and retention under load still need a physical fit check.

Bambu Studio completed the slices. All three layouts containing 02 and the test sample left the straight 3.6 × 1.4 mm path clear with bridge toolpaths over the opening. The command-line log reported floating-fill calculations on the production plates and an invalid T65535 during unload. The editable projects contain no G-code. Re-slice with your H2S profile and check the infill, bridges and end sequence before printing.
