from pathlib import Path
import shutil,os
R=Path(os.environ['R']);D=Path(os.environ['OUT'])
prefix='https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/'
links=f'[Main printer]({prefix}e1fc7d536dc0dd2fdafa8b66) · [20 Magnetic lift]({prefix}2f66a79cf1aec021b9964c3c) · [24 Wiring references]({prefix}2e1ffc80ba6d432499a97ac8) · [25 Loop motion]({prefix}e45279864a3a5b89c7e8180b)'
(D/'Read me.md').write_text(f'''# R2 250 · Heated bed wiring

{links}

In the **00 Trident R2 250** assembly, filter by **Bed wire** to see the harness under **20 R2 magnetic lift**. Filter by **Cover 01** and use the eye next to the removable lid to see the loop behind it. The normal view has the lid fitted. The plate is shown at 15° toward 330° with zero centre lift.

[Under the bed](Plate%20leads.png) · [Rear channel](Rear%20return.png) · [Side view](Teal%20bed%20loom.png)

## What follows the bed

Tab 20 has one new feature, **Teal bed harness 1**, after the cover. Tab 24 holds the separate parts at their level positions. Tab 25 uses the three ball centres to reconstruct the tilted plate. The thermal fuse jumper, protective earth ring, sensor pair, heater leads, three 221-412 references and their carrier follow the bed. The two ties on the saddle follow the rear carriage. The tray ties and bay leads stay fixed. The existing SHT36 umbilical and servo lead have not changed.

The flexible length is represented by an Ø8.5 mm sleeve. The short bow accommodates tilt, and the longer inverted U rises by half the rear carriage displacement. The model solves the side bow for roughly constant length. It does not simulate physical sag, friction, torsion or fatigue. The separate bed-end carrier and strain relief are space reservations. Their attachment to the plate has not been engineered for production.

Teal (#20D2BC) matches tab 37 and identifies the route in CAD only. The five bay tails are labeled heater L, heater N, protective earth and bed thermistor A/B. They stop before the actual electronics. No mechanical Z switch pair is included. There is no modeled bed-mounted switch on this lift. The reference follows the [R2 connections on pages 186–187](https://raw.githubusercontent.com/VoronDesign/Voron-Trident/main/Manual/Assembly_Manual_Trident.pdf#page=186) and [bed circuits on pages 243–246](https://raw.githubusercontent.com/VoronDesign/Voron-Trident/main/Manual/Assembly_Manual_Trident.pdf#page=243) with a chain-free mechanical route.

## Verification and limits

The live lift regenerated with 167 solid parts, up from 134, and the new parts appeared in Main. The two local STEP snapshots contain the 33 wiring bodies only. The local reference uses analytical arcs and Bézier curves. Onshape uses an interpolated sweep through corresponding points. Small differences in the bends are expected. **24 Heated bed wiring.step** contains the 32 source solids without the generated moving sleeve.

The [local clearance study](Sampled%20cable%20path.csv) uses 145 orientations including level, 5–30° tilt at 5° increments and headings every 15°. At each orientation the study includes the stroke-limited low and high centre heights. It uses saved geometry and a parked gantry. Dimensions are in millimetres and angles in degrees. The signed crossbar-plane value is a height comparison with Z −170, independent of XY. A separate check against the cropped static mesh found at least 18.17 mm between the convex hull of the plate wiring and those stationary parts at the sampled limits. The upper bed corners still have the pre-existing gantry restrictions. Do not use the sample heights as operating limits.

The moving sleeve length in this study runs from the bed boot to the bay boot. It is approximately 584 mm and excludes bare lead lengths and terminal allowance. The 28.5 mm upper return radius is only one bend. The small free bow gets tighter, to about 11 mm estimated centreline radius in the most demanding samples. The sleeve is close to the saddle pads by design. The existing deck entry has only about 0.63 mm nominal clearance to nearby metal in the original cover study, with no edge protection or tolerance allowance. These checks do not clear an actual harness for use.

Before any physical build, verify the actual conductor ratings and identification, bend limits, thermal protection, protective earth, restraint and insulated deck entry. Check motion independently supported and unpowered. Refer to [Voron electrical guidance](https://docs.vorondesign.com/build/electrical/index.html). The stock connector envelopes come from [VoronDesign Trident R2 CAD](https://github.com/VoronDesign/Voron-Trident/tree/VTr2-20260624/CAD) with simplified lever details added in this model. See [Voron license](Voron%20LICENSE).
''')
shutil.copyfile(R/'Source/Voron LICENSE',D/'Voron LICENSE')
note='The **Teal bed harness 1** feature now follows the cover in tab 20. It adds the plate leads, connector references, flexible sleeve, ties and five unconnected bay tails. In Main, filter by **Bed wire** to find them. The flexible path is a CAD reference and still needs physical validation.'
for f in [R/'Read me.md',R/'Inside bed cable cover/Read me.md']:
 s=f.read_text()
 s=s.replace('The illustrated heater wiring is a fit reference only and is absent from the live assembly.',note)
 anchor='[Hardware and clearance checks]' if f.parent==R else '## Print in one job'
 if '25 Loop motion' not in s and anchor in s:
  s=s.replace(anchor,links+' · [Harness study]('+('Bed%20wiring' if f.parent==R else '../Bed%20wiring')+'/Read%20me.md)\n\n'+anchor,1)
 f.write_text(s)
