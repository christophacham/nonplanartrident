# DownDraft 4010 · V17 rounded cover

[Saved V17 assembly](https://cad.onshape.com/documents/6e6c3492d7efc0a26e855068/v/de012b575803555447065c69/e/a7ff85bbf95e998897680908) · [V17 workspace](https://cad.onshape.com/documents/6e6c3492d7efc0a26e855068/w/d2749952338cd71e23b485dc/e/a7ff85bbf95e998897680908) · [V17 Part Studio](https://cad.onshape.com/documents/6e6c3492d7efc0a26e855068/w/d2749952338cd71e23b485dc/e/dd8e6273923a4b721928d58d) · [Previous V16](https://cad.onshape.com/documents/6e6c3492d7efc0a26e855068/v/6df17f2e6d572c7cc51c63a8/e/a7ff85bbf95e998897680908)

**Upgrading V16** — print just one rounded cover. Use the face-down STL or the editable H2S project. Reuse the V16 hardware, both DD13 ducts, the fans and the silicone sock. Fit two M3 heat-set inserts at the top of the new cover. The lower bores remain plain.

## Option B

The two mirrored curves meet in a smooth central arch. A 0.40 mm bevel continues around the lower edge. The narrowest visible rim beside either screw measures about 1.58 mm. The 5 mm lower seats and the fan opening are unchanged.

The cover alone reaches a modeled all-direction cone of 22.54° versus 27.33° for V16. The sock still limits both assemblies to 20.15°. The new lip clears that cone by about 1.75 mm vertically at its closest point. This is a static geometric comparison using the modeled nozzle rim. It does not establish a safe bed angle. Check your real nozzle length, fitted sock and travel before use. Without the sock, the new cover now limits clearance ahead of the bare hotend.

## Hardware and fit

| Location | Stock 4010 | V17 |
|---|---|---|
| Down from the hotend mount into the cover | 2 × M3×6 button heads and 2 heat-sets | Same. Install before the cutter and extruder block access. |
| Upper front holes | 2 × M3×25 socket heads | Same. Both heads seat inside the ducts and both shanks reach the carriage. |
| Lower front holes | 2 × M3×35 socket heads | 2 × M3×40 socket heads. The extra 5 mm accommodates the new cover seats. |
| Lower sides | 2 × M3×6 button heads into cover inserts | Omitted. The trimmed cover has no lower side insert pockets. |

See the [Voron DownDraft manual](https://raw.githubusercontent.com/VoronDesign/voron-downdraft/main/Manual/DownDraft_Assembly_Manual.pdf), pp. 14, 21–22, 27 and 30–31, and [original BOM](https://github.com/VoronDesign/voron-downdraft/blob/main/BOM.md). The stock manual assumes the long cover with four inserts. This short cover retains only the two at the top. The dimensions below compare the project's V4 StealthChanger 4010 STEP with V17.

## Print and assemble

1. Use the H2S project or face-down STL. The H2S test used ASA, a 0.4 mm nozzle, 0.20 mm layers, four requested walls, Arachne and removable supports from the plate. Select your own plate and material and re-slice. Check both lower seats and the thin sections near the upper inserts in preview. Clear all support from the holes and recesses.
2. Dry-fit the cover straight on from the front before installing the top inserts. It should seat without using the screws to force it. Check fan rotation, wire routing and the silicone sock. The cover slides between the ducts and the front of the hotend mount.
3. Remove the cover and set both top M3 inserts straight and flush. The reference insert is 5 mm OD × 4 mm long. The pockets have a 4.6 mm cylindrical bore and a chamfered lead-in. The narrowest wall separating each from the adjacent screw passage is about 0.26 mm in stock and V17. On the H2S slice it is one extrusion wide. After the inserts cool, check that the plastic has not bulged into either front opening. Pass both M3×25 heads through freely before assembly.
4. Install the two vertical M3×6 button-head screws through the hotend mount before installing the cutter. The left driver path is obstructed once the cutter carrier is fitted. Check both heads are below the top surface. The modeled gap to the carrier above the left head is only about 0.08 mm.
5. Fit the two M3×25 screws through the upper front holes, then the two M3×40 screws below. The lower heads seat against the orange cover. The shanks pass through the cover and ducts into the carriage. Start all threads by hand, check engagement and confirm that nothing bottoms out before tightening evenly in a cross pattern. Stop if anything binds or distorts.

## CAD and slice checks

- As in V16, both lower mounts blend into the wall. Their main wall thickness is 1.20 mm, up from 1.05 mm in V15. At the tapered tip the minimum is 1.02 mm. Each seat is 5 mm long with a 3.30 mm through hole. The outside crescent makes room for the existing duct. The waves and cooling passages are unchanged.
- The vertical top M3×6 screws overlap the modeled 4 mm inserts by about 3.2 mm, with about 1.8 mm from the tips to the bottom of the plastic pockets. The nominal gap from insert face to mount is 0.34 mm in both versions. Check seating on the hardware. Heat-set plastic displacement and clamp deflection are not modeled.
- The front M3×25 screws project roughly 5.2 mm into the carriage, about 3.2 mm beyond the start of its insert recess. The original left shank overlapped the carriage bore by 0.025 mm. Centering the screw models on the carriage shifts them inward by 0.125 mm left and 0.065 mm right, leaving about 0.10 mm radial clearance at each carriage entry. No holes or duct shapes changed.
- The lower M3×40 screws project about 4.71 mm into the carriage. A 4 mm insert flush with the rear face would give about 2.7 mm axial overlap. Dimensions describe modeled reach. Actual thread engagement depends on the insert, chamfer and screw length.
- Neither new lower shoulder intersects its duct. Main shoulder clearances are about 0.15–0.16 mm. The tightest screw-to-duct gap is about 0.08 mm at the lower left. The assembly mesh still shows tiny overlaps at existing mating seams, mainly at the top, under 0.09 mm³ total per side. The modeled heat-set inserts intentionally overlap the plastic.
- The V17 cover STEP reopens as one valid solid. The print mesh is one closed volume with no detected self-intersections. Bambu Studio returned success with 82 layers, about 60 minutes including setup and 11 g on the test profile. Both seats get support. The command-line run also logged a T65535 end command error and a graphics preview error. The editable project contains no machine G-code. Physical fit, heat, vibration and strength remain untested.

## Files

- **DD17 - H2S.3mf** and **DD17 - print face down.stl** are alternatives for the same cover. The ASA trial estimated 59 min 46 s and 11.06 g. Re-slice with your own filament and printer profile.
- **DD17 - rounded cover.step** replaces the V16 cover in toolhead coordinates. Use that one part when the rest of the hardware is already present. The optional **DD17 - mounting set.step** also includes the two M3×40 models. The upper hardware file is unchanged.
- **DD17 - assembled toolhead.glb** is for visual inspection. Use the STEP for dimensions.
- **R2 250** contains the same toolhead in the full printer coordinate system. Only file 32 changes from V16. The full-printer Onshape document is separate and was left unchanged.
