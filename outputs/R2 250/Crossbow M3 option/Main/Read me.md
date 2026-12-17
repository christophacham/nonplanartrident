# V29 · M3 Crossbow in Main

[Main printer](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/e1fc7d536dc0dd2fdafa8b66) · [Saved V29](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/v/d4c18a33fc55271fc9fb8743/e/e1fc7d536dc0dd2fdafa8b66) · [39E dock](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/3d9902488e6905f695368735) · [39C exploded view](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/63de5353e9b9c570508791eb)

Open the assembly **00 Trident R2 250 - Nonplanar**. In Named views select **39E - M3 dock, front left**. The rigid instance in the R2 installation group holds 25 dock bodies, including the spring shown as a coil and two eyes. It contains no sample extrusion or toolhead references.

Tab 39E uses the same STEP source as 39C. In 39E, **Install M3 dock 1** places it on the front-left upright. Leave screw drop at **0 mm** for printing. Use **M3 screw option 1** in 39C to explore the 11 mm drop and complete cut sequence. Clear **Explode screw and insert** for the bench. For printing, use the [assembly and fit instructions](../Read%20me.md). The STEP here is a parked assembly reference with occupied insert seats.

The dowel dock is still available. Suppress 39E and unsuppress 39B to select it instead. For servo use, suppress both passive docks and unsuppress 36 and 37. Check the servo wiring before physical use. Avoid enabling two mechanisms at once.

Onshape reported no top-level interference with 39E in separate checks against chassis 10, toolhead 30A, hose and umbilical 42, and harness 65 at the displayed pose. The motion calculation is a separate bench study. Leave the 16 × 25 mm front-left corner clear and enter from the right only. Check actual screw length, lever wear, fit and unloaded return by hand. The M3 contact geometry changes the start and end of the press. Do not reuse a motion command from the dowel version. No printer firmware or machine settings changed.
