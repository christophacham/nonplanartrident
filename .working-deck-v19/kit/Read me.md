# Trident R2 250 · Heat-set electronics deck

[Main deck](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/2efc08800fc2ecccfe8eed4b) · [Edit the joint feature in 50A](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/fcf7bb9b6cc40e6528a9fafd) · [V19 printer before conversion](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/v/6cd5106938653a0b46ab490b/e/e1fc7d536dc0dd2fdafa8b66)

All 12 deck joints now take the same Voron M3 heat-set insert. Three rear and three front joints changed. The six center joints, screw positions and cable-tie openings stayed in place.

![V19, Main and a simulated view of the fitted inserts](Deck%20joints.png)

## Choose a print

| Build | H2S project | Estimated ASA and time |
|---|---|---|
| Try the actual joint first | [Two test halves](Test%20the%20M3%20joint.3mf) | 7.5 g · 38 min |
| Upgrade from V19 · reuse 01 and 04 | [02 Power and 03 Front corner](Reprint%20only%20-%2002%20and%2003.3mf) | 314 g · 12 h 34 min |
| New deck · print both plates | [A · 01 and 03](Full%20set%20A%20-%2001%20and%2003.3mf) and [B · 02 and 04](Full%20set%20B%20-%2002%20and%2004.3mf) | 561 g · 22 h 46 min |

Print the upgrade **or** the full set. The optional test uses one extra insert and one screw. Heat-set the insert into B, allow it to cool and screw A to B. Check that the faces close flat and the head sits flush without the insert lifting or spinning.

The projects use the H2S, a 0.4 mm nozzle, textured PEI, 0.20 mm layers, four walls, five top and bottom layers, 22% gyroid, a 4 mm outer brim and support from the plate only. Keep the smooth chamber face down. Confirm the filament and plate before slicing.

## Fit the deck on the bench

1. Remove the ledge supports. Check the [insert map](Insert%20map.png). Brass marks only the 12 panel joints. **02 Power takes nine inserts** along the center and rear. **03 Front corner takes three** across the front. The BLDC board on 01 takes four additional inserts if installed. Frame and equipment hardware is separate.
2. Seat the **Ø5 × 4 mm Voron M3 inserts** from the electronics side, flush with the round pads. Each joint has a Ø4.4 mm pilot 5 mm deep, leaving 1 mm beneath the insert. See the [CNC Kitchen Voron M3 dimensions](https://cnckitchen.com/s/CNCKitchen_Heat-Set-Insert-Dimensions-and-Design-Guidelines.pdf). Let the parts cool.
3. Lay 01 on its smooth face. Fit 03 over the front lip, place 04 at the rear and lower 02 onto the three lips. Support the assembly as you turn it over.
4. Start **12 M3 × 8 mm 90° countersunk screws** from the smooth chamber face. Check that the edges are square, the seams close flat and the heads and tips clear before tightening evenly. Thread any ties that will sit under equipment before mounting the boards.

## Verification

The STL panels come from the Main export. The [four-body STEP](Heat-set%20deck%20-%20installed.step) reproduces the change locally in assembly coordinates. The brass in the images illustrates installation. Panels 01 and 04 matched the V19 meshes. No nut recesses remained. All 12 screw paths and 499 modeled tie routes across 218 hexes cleared, using a 3.6 × 1.4 mm strap. Onshape found no panel overlaps or cross-group interference in the selected checks against the skirts, display and Pi, power models, RS25 enclosure and supports. Physical fit, insert retention and warping remain untested.

Bambu Studio completed all four slices and the brims fit the plate. Its log reported a floating-fill calculation error on the production plates and an invalid T65535 command during unload on all plates. These editable projects contain no G-code. Re-slice with your installed H2S profile and inspect the first layer, ledges, infill and unload sequence before printing.
