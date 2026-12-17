# DownDraft Bambu · Trident R2 250

## V45 · Dual 4010 routing

The shared folder retains the electrical cable, rear anchor and spool. The CPAP tube and filament now follow 42A. Dual 4010 activates 42B with black sleeve, rear saddle, three paired guides and the alternate feed path. [Fit notes and files](../42B%20Braided%20umbilical/Read%20me.md). Earlier V43 counts and routing notes are historical.


## Switching heads in Main

In [00 Trident R2](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/e1fc7d536dc0dd2fdafa8b66), use **DownDraft** just below **Bed Type**. V42 is the recovery point before this change. CPAP and Nonplanar Hybrid V2 are the defaults.

| Assembly entry | CPAP | Dual 4010 |
|---|---|---|
| 30 Shared | One SHT36 umbilical, rear clip and bond pad, spool, PTFE and filament | Same installed instances |
| [30A head](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/f37a909269a966ee36039a0c) | CPAP sides and inlet | Suppressed |
| [42A hose and guides](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/456c789c3569c4b975db4d32) | Hose, cuffs, bands, three dual saddles, rear keeper and two sliding PTFE guides | Suppressed |
| [39E M3 Crossbow dock](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/3d9902488e6905f695368735) | Installed on front-left upright | Suppressed |
| [30B head](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/524e5aa3394b12a08b73cfb0) | Suppressed | Two 4010 blowers, left and right DD13 ducts |
| [39F fixed stop](../39F%20Fixed%20stop/Read%20me.md) | Suppressed | Front-left upright, grouped with 30B |
| 41 and 65 | Frame-mounted Eco blower, rear PTFE inlet and machine harness | Remain installed, no CPAP air hose |

The common folder and 42A reference the same source studios. In 00, 42 supplies part 02 and parts 11–12, and 43 supplies 01–07. In 42A the complementary selections provide the eleven hose-related parts. The source names still mention CPAP. A suppressed child is deliberately absent. Check both selections when adding parts to these studios.

### Cutter and routing limits

The red component in the front-left corner is the 39E slide. Its M3 × 20 screw operates the Crossbow lever. The CPAP inlet drives the slide. At the original drive point the local CAD mesh check gave contact on the CPAP inlet, a 19.70 mm gap to the nearest 4010 cooling part and a 1.05 mm minimum gap to shared hardware. The 4010 folder uses a separate fixed 39F bracket that presses the existing lever directly. Use named view **39F - Dual 4010 stop, front left**. Remove 39F physically before fitting CPAP. The trial contact motion needs a bench check. The archived 39B and 36/37 assemblies stay suppressed.

The 4010 fan bodies and ducts are installed. The centered cable geometry is retained. The hose-free moving route needs its own restraint and travel check. Local fan leads, electrical assignments and firmware were not changed or tested. The frame-mounted blower remains in the assembly and in the parts list. CAD selection does not switch physical fan outputs.

### V43 configuration check before 39F and 42B

All eight combinations were exercised in 00. These are flattened BOM row counts at the check, not purchase quantities. The 36-row difference is the 11-part hose group and the 25-part dock. CPAP with Hybrid V2 matched the baseline before the edit.

| Bed Type | CPAP | Dual 4010 |
|---|---:|---:|
| Nonplanar Hybrid V2 | 1,187 | 1,151 |
| R2 mounts - chainless | 1,164 | 1,128 |
| Compare both | 1,395 | 1,359 |
| Bare chassis | 956 | 920 |

## Editing

Studios 31–35 and 39F are in **30 DownDraft - Part Studios**. To edit a component from the head, right-click the part and choose **Edit in context** or switch to its Part Studio. Both heads share 31 and 32. 30A uses all of 35 and suppresses the two 4010 fans in 31. 30B uses 33 and 34, keeps both fans and suppresses only the first four air parts of 35. The other 15 bodies of 35 provide the SHT36, hardware and plug in both variants. The components are inserted as [rigid Part Studios](https://cad.onshape.com/help/Content/Assembly/insert_parts_and_assemblies.htm). Existing geometry edits and new parts within them propagate automatically. For a new independent Part Studio, insert it in the head and constrain it there. Keep the head rigid for the printer's installation group.

| Studio | Geometry | Local file at integration |
|---|---|---|
| [31 Hardware](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/fa7dcd04ebc0ba141e680df3) | Bambu hotend, upper mount, Nebula, Crossbow, fans, carriage, shuttle and hardware | [STEP](31%20DownDraft%20Bambu%20-%20hardware.step) |
| [32 Wave cover](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/a6ce45e180cefb74da51159c) | V17 low rounded cover, two M3×6 top screws and two inserts | [STEP](32%20DownDraft%20Bambu%20-%20wave%20cover.step) |
| 33 Left 4010 | DD13 duct with internal guides | [STL](../33%20DD13%20left%204010.stl) |
| 34 Right 4010 | DD13 duct with internal guides | [STL](../34%20DD13%20right%204010.stl) |
| [35 Integrated CPAP](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/0360044f5df645313eaedc71) | Full-height sides, bridge and SHT36 reference | [STEP](../Integrated%20CPAP/35%20DownDraft%20-%20integrated%20CPAP.step) |

31 and 32 start with imported solids. 33 and 34 are meshes. For a revised mesh, update its existing source tab under **99 CAD imports - source files**. Local files and the separate comparison document do not sync with Main. The CPAP blower remains separate from the dual 4010 toolhead.

## Integration checks

The upper mount has a Ø5.10 × 3.40 mm recess for the Bambu pilot. The original hotend and shuttle positions are unchanged. The two lower screws are M3×40 and the two aligned upper screws are M3×25. The cover and hardware use the R2 printer coordinate frame. No clearance guide or additional hotend variant was inserted.

Onshape reported no interference in the two-part check of the hotend and revised upper mount. The assembly error filters returned no entries in the head or printer. The four extra top fasteners appeared automatically in the printer, and the V20 mount name propagated from 31 to the head and the printer. These checks cover CAD references and the pilot interface. The [fan pocket and hardware fit checks](../../DownDraft20/DD20%20-%20Fit%20notes.md) still apply. No physical build or full travel validation was performed.

[Source/build.py](Source/build.py) recreates the integration STEP files from the local DD17 printer set and DD20 Bambu mount using CadQuery 2.8. It also checks the imported mount, front hardware, and screw clearances. Subsequent Onshape edits live in Main.
