# Trident R2 250 · Center waves and accent fan covers

[Balanced twin 12032 in Onshape](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/32df787d6a5d08deab38a233) · [Feature Studio 40A](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/a01615815923ef76e4b05663) · [Full assembly](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/e1fc7d536dc0dd2fdafa8b66)

The black housings have four centered waves and plain shoulders. The two red covers are identical. Their 82 mm openings leave 3 mm around the nominal 76 mm intakes. The covers are cosmetic and leave the impellers accessible.

![Installed cover and duct](Accent%20cover.png)

## Print

For existing R2 balanced ducts with the same three mounting holes, print just the red pair. Changing the artwork requires reprinting the black ducts. The STL and individual STEP files are in print orientation. The installed STEP is for assembly review.

| H2S project | Runs | Orientation | Estimate per run |
|---|---:|---|---|
| H2S - two accent covers | 1 | Both flat backs down, bevels up | 1 h 35 min · 38.7 g total |
| H2S - Nonplanar duct | 2 | Flat outer back down, waves up | 23 h 23 min · 480.6 g |

Both editable projects use ASA, 0.4 mm nozzle, 0.2 mm layers, four walls, five top and bottom layers, 40% gyroid and no supports. The covers use a 4 mm outer brim and the duct uses 6 mm. Bambu Studio completed both trial slices with zero support time and no plate warnings. Its command-line log flagged T65535 during AMS unload. Reslice for your printer, plate and spools. No machine G-code is included.

## Shared screws

![Fan mounting](Fan%20mounting.png)

1. Check that your fan has the 32.2 mm through bosses shown here. The upper left and both lower screws line up when viewed from the intake with the outlet up.
2. Seat the fan with its existing exhaust seal and route the wires through the open side slot. Place the cover flat against the fan with its beveled face toward the bed. **Remove the former 2 mm washer stacks.** The 2.4 mm cover takes their place.
3. Use three M3 × 40 button-head screws per side. Each screw passes through the cover and fan into a flush M3 heat-set insert in the duct. Nominal projection is 5.4 mm into a 6.1 mm blind hole. Check the actual screw projection, especially if your fan has thinner tabs. Only 0.5 mm of material separates the bottom of the hole from the outside of the print.
4. Both sides use the same print. Rotate the opposite assembly 180° about the vertical axis. Support the blower when removing a cover because the screws secure both parts.

The existing insert seats are unchanged. The original notes specify 5.7 mm-long inserts in Ø4.10 mm pilots. Compatibility with 5 mm OD × 4 mm Voron deck inserts has not been established. Check your insert's recommended pilot before installation.

![Exploded assembly](Exploded%20view.png)

## Edit and verify

In **40 Balanced twin 12032**, edit **R2 Nonplanar duct waves 1** for the logo and **R2 accent fan covers 1** for the thickness, inlet diameter and screw visibility. Suppress the cover feature to remove both covers and their fastener references. **01 Colors** controls the accent color and the color swap. The supplied print files use the default dimensions and colors.

Onshape reported no interferences within the 12 selected cooling parts. Both exported ducts retain their original fan pockets and air passages. The screw models are simplified and the inserts are illustrated only. A conservative box around each cover and its screw heads cleared the bed by at least 16.1 mm across 2,161 sampled mid-stroke poses from level to 30° tilt. The installed 15° pose gave 27.5 mm. Separate holder height samples also cleared these boxes. This check excludes loose wiring, vibration, thermal movement, manufacturing tolerances and full-stroke combinations. Physical fit and airflow are untested.
