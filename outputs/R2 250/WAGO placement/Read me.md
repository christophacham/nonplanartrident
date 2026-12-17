# Trident R2 250 · Electronics mounting review

[Orbit the bay](Inspect%20mounts.html) · [53 Bay equipment](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/2af9d1fde7245b2a020db14b) · [Main](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/e1fc7d536dc0dd2fdafa8b66)

View the underside with the display at the top. Main, the Part Studios, the wiring CSVs and the print files are unchanged. All views use the parked CAD position. The illustration cuts away the bottom cover. The inlet and switch are also hidden in the corner views.

## Existing hardware

The three five-position connectors are active in 53 Bay equipment. The imported names all end in “Power supply”. Select 2780, 2782, 2783 and 2784 together and use Isolate. The first lies along the left rail and the other two follow the rear rail. 2784 is the original L-shaped carrier. The two ears fasten to the rails with the two M5 screws 2779 and 2781. The moving-bed 221-412 and 221-413 holders are separate.

I compared the installed geometry with the named 221-415 and 3x WAGO_221-415_mount meshes in the earlier Bottom Assembly with Front 104 export. After aligning the axes and centers, the three connector vertex sets matched to within 0.06 mm and the holder to within 0.09 mm. The imported connector envelope measures 29.8 × 18.6 × 8.15 mm. Check an actual [WAGO 221-415](https://www.wago.com/us/wire-splicing-connectors/compact-splicing-connector/p/221-415) against the clip, since the [catalog dimensions](https://pimassetsprdst.blob.core.windows.net/assets/apc_Original/91/94/130799194.pdf#page=3) are 30 × 18.6 × 8.4 mm.

| Location | Mechanical finding |
|---|---|
| Panels 02 and 04 | Nominal 1 mm gap between 2784 and each adjacent panel. No holder-to-panel overlap in the mesh check. |
| Existing pocket lips | Small overlaps occur at the clip details in the original closed assembly. Test the snap fit and retention on actual parts. |
| 2780 | The LP and LN blower jackets are about 0.86 and 1.20 mm from the closed connector. Both cross a 17 mm service-space check above its lever face. Allow for lever movement and edge protection before fixing the leads. |
| 2782 and 2783 | The IEC hardware hides the pair in projection. The nearest IEC body is about 22.5 mm from 2783. Open-lever and hand access require a physical check. |

## Electronics

Panel 02 carries the large 24 V unit and the small 5 V unit. Panel 01 has four controller posts at 90 × 150 mm, the relay bosses spaced 48.75 mm apart and the four front fan-control seats at 41 × 34 mm. The fan board outline is provisional. Studio 52 holds the front display and Pi. The proposed DC holder fits on panel 03.

## Routing conflict

The current J5L, J5N and J5P are generic envelopes, shown purple in the comparison view. The corresponding paths in 65 terminate there, away from the corner hardware. The [R2 manual, page 224](https://raw.githubusercontent.com/VoronDesign/Voron-Trident/main/Manual/Assembly_Manual_Trident.pdf#page=224) places five-way WAGOs in mains distribution. Inspect the actual wiring before assigning any individual socket.

The current table assigns four entries to J5L, four to J5N and six to J5P. The unverified A35 to J6 frame connection is one of the six. A 221-415 has five positions on one potential. Resolve the actual protective-earth scheme, including the user's nonmetal frame, before changing the routing. Do not remove other protective bonds by assumption. Keep the printer unplugged for fitting and have a qualified person check the mains installation.

## Optional DC pair

A mockup of two additional connectors at the front right keeps the DC proposal separate from the rear set. The carrier footprint is 70.6 × 34.6 mm. Its two 2.8 mm attachment straps use unoccupied web positions HX008 and HX002. Their centers in installed millimeters are (−146.98, 47.00) and (−111.78, 47.00). Two reliefs avoid the existing fan ties. One connector would serve +24 V and the other 0 V. The current J1 table counts four positive connections and five returns, including D12. Verify the branch loads, wire sizes, common reference, protection and strain relief.

The proposed closed geometry cleared the checked equipment and deck. The closest existing tie was HX007 at 1.38 mm and the nearest wire was FL1 at 2.36 mm. No new termination routes were fitted. This is a placement study only. Confirm lever swing, fixing strength, wire bends and connector tolerances before printing or wiring.
