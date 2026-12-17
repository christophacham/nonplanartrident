# V26 · Passive Crossbow in Trident Main

[Main printer](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/e1fc7d536dc0dd2fdafa8b66) · [Saved V26](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/v/fece9b181c112ec68a0f6a9c/e/e1fc7d536dc0dd2fdafa8b66) · [Installed dock · 39B](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/42c45fc11f0b39ae12793d0c) · [Motion bench · 39](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/1f16b22564d83a9543df7888)

In the main assembly, open Named views and select **39B - Passive dock, front left**. The 24 dock bodies are a rigid instance in the R2 installation group. The dock sits on the inside of the front-left post and uses the original servo mounting datums. No test frame or toolhead sections are included. The main DownDraft and the CPAP duct are unchanged.

In **39B**, **Install passive dock 1** sets the pin drop. Leave it at 0 mm for normal motion. Preview up to 11 mm only when checking clearance. The separate **39** bench provides synchronized lever and head motion. The two studios use the same imported source. The FeatureScript in this folder includes both commands. The STEP is a parked reference in printer coordinates. Use the [V24 build files](../Read%20me.md) to fabricate the dock.

The MG90S dock in 36 and the motor lead and clips in 37 are suppressed. To restore that setup, suppress 39B and unsuppress 36 and 37 in the assembly. The broader wiring model in 62 retains its original provisions.

Onshape reported no top-level interference between 39B and chassis 10. The larger Onshape check did not finish. An independent comparison of the parked dock with the available centered head and carriage, CPAP bundle and routed harness meshes found no overlap in their modeled positions. These are static checks. The earlier bench motion study still applies. Allow 16 × 25 mm at the front-left, enter from the right only and verify the actual spring and release before powered motion. The CAD change does not configure the machine.
