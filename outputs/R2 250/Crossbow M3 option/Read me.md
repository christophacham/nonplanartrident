# Crossbow M3 · V29 installation and 39C bench

[Main printer](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/e1fc7d536dc0dd2fdafa8b66) · [Saved V29](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/v/d4c18a33fc55271fc9fb8743/e/e1fc7d536dc0dd2fdafa8b66) · [39E dock](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/3d9902488e6905f695368735) · [39C exploded view](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/63de5353e9b9c570508791eb)

[Installation and fallback instructions](Main/Read%20me.md)

[Live option](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/63de5353e9b9c570508791eb) · [Saved V28](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/v/54a115902c4fdc5ea5f30e07/e/63de5353e9b9c570508791eb) · [Motion](M3%20screw%20cycle.mp4) · [Motion controller](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/368362f072ee353563b27a4e)

![M3 hardware installed, exploded and in section](M3%20installation.png)

The printer uses 39E with the original toolhead, cutter lever and CPAP duct. Tab 39C keeps the test bench separate and 39B retains the smooth dowel for rollback. Build the guide and slider from this option together. The new slot, bushings, collars and fasteners differ from 39B.

## Onshape

Open 39C and double-click **M3 screw option 1**. The initial view separates the three contact parts. Clear **Explode screw and insert** for the complete bench. **Show slide and screw only** isolates the assembled nose and slide. With both boxes off, use the cycle percentage to inspect entry at 0, deployment at 25, lever press at 50, release at 75 and return at 100. **Hide duct section** removes the two reference sections from the view. Press F to fit after changing views.

## Parts to have on hand

The screw lengths, insert size and roll-in nuts appear on the [SIBOOR Trident kit BOM](https://github.com/SiboorBR/Voron-Trident/blob/main/Trident%20BOM.md). Use a 2.5 mm hex key throughout. This check covers the passive cutter option. The spring is specific to this mechanism.

| Qty | Item | Location |
|---|---|---|
| 6 | M3 × 12 socket-head cap screw | Two on the 2020, two guides and two spring anchors |
| 1 | M3 × 20 socket-head cap screw | Top-down lever contact, measured under head, standard head Ø5.5 × 3 mm |
| 5 | M3 × 5 mm OD × 4 mm long Voron heat set | Four in the slider, one in the bracket |
| 2 | M3 roll-in T-nut | 2020 front-left upright, 6 mm slot |
| 1 | 5 × 20 mm tension spring with 0.4 mm wire | Existing return spring if validated, nominal ESS 3688. Check both eyes on the Ø4 mm collar lips. |
| 8 prints | One guide, one slide, two flanged bushings and four matching collars | Print parts 01–04. Parts 05–06 are test pieces only. |

The contact screw passes through a Ø3.2 mm lower guide. Its 20 mm length minus the 7.55 mm nose stack leaves 12.45 mm exposed. The screw model represents the thread crest diameter. The actual thread touches the lever. Inspect for scoring, catching, loosening and wear before relying on repeated cuts. Keep the smooth dowel if the lever shows damage.

## Print and assemble

1. Start with the [H2S fit plate](H2S%20-%2001%20Fit%20coupon.3mf). The dot marks on the strip identify 4.30, 4.40 and 4.50 mm pilot diameters in ascending order. Test the middle hole first. Use an actual insert and check alignment and retention. The nominal pilot is Ø4.40 × 4.53 mm deep. The separate slot gauge tests one bushing, and two collars test one spring eye. Measure these tiny printed parts before assembly.
2. Print [the full plate](H2S%20-%20Complete%20M3%20alternative.3mf), or use the [slider](H2S%20-%2002%20Slide.3mf) and [guide with bushings and collars](H2S%20-%2003%20Guide%20and%20bushings.3mf). The [individual files](Parts) have insert pilots. The bench STEP has occupied seats and references.
3. Seat the five standard inserts flush. Fit the M3 × 20 from the top **before installing the slide**, or with the slide fully parked and access clear. When deployed, the upper spring screw blocks a straight driver. Check that the head seats flat without forcing the insert down. Allow the plastic to cool before tightening.
4. For each guide, put an M3 × 12 through a flanged bushing from the flange side, then pass its barrel through the 5.5 mm slot into the sliding assembly. The barrel seats against the insert. The Ø5.2 mm barrel is 6 mm long across a 5.5 mm guide web. Check that tightening leaves the slide free and that neither flange drags.
5. With the slide raised, fit each spring eye between two collars. The narrow lips face each other inside the eye. The pair forms an 8 mm stack. Use one M3 × 12 screw per anchor. Tighten gently and confirm that both eyes pivot. If the lips fuse or split, correct the print before use. Use two more M3 × 12 screws for the frame. Check against the actual T-nut depth before tightening.

![Guide and spring stacks](Guide%20and%20spring.png)

The combined H2S project is estimated at 23.16 g and 2 h. The fit plate is 4.44 g and 38 min. Bambu Studio 2.9.2.65 reopened and sliced the four projects with code 0 and blank plate warnings. Studio's console flagged T65535 in the H2S end sequence. Review the end sequence and support removal in Studio. Settings use ASA in slot 1, 0.4 mm nozzle, 0.16 mm layers, five walls and 35% gyroid. No machine-ready G-code is included. The project omits printer sound commands.

## Fit and operation

The final screw axis is 0.39 mm farther out from the post and 0.75 mm toward the front relative to the dowel. The revised nose leaves 1.00 mm minimum radial plastic around the installed insert. A rigid-body check found 0.59 mm minimum screw clearance on entry and 1.41 mm at the head envelope. The [85 approach samples](Checks/engage.csv) and [79 press samples](Checks/press.csv) showed no unintended overlaps. The intended upper stop contact occurred at 11 mm lift. The parked sweep gave a conservative lower bound near 0.51 mm outside the reserved corner.

**Do not reuse the dowel stroke.** The modeled screw first contacts at 0.85 mm rearward and reaches the trial 19° rotation at 9.78 mm total rearward travel. These are geometry results, not machine commands. Enter from the right, lower the contact with the final 11 mm of leftward travel, hold X while pressing and releasing, then exit to the right. Allow the 16 × 25 mm front-left keep-out on all routes including homing and recovery. [Rejected side entries](Checks/edge.csv) include collisions.

The [structural screen](Checks/Load%20study.md) estimates deformation only. Check the thin wall, heat-set security, full return, actual spring tension, duct compliance and thread wear on the bench before powered use. The existing toolhead needs no attachment or machining. Source/rebuild.py regenerates the geometry in a separate Rebuilt folder using CadQuery, NumPy and trimesh. Update the motion reference positions if reshaping parts.
