# Trident R2 250 · Chainless bed options · V41

[00 Trident R2](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/e1fc7d536dc0dd2fdafa8b66) · [20A R2 mounts](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/c017f1521dbc0ba6e979fc2a) · [20F shared housing](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/7df5c5c7a8b329ffcd3f6f6b) · [20P calibration study](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/72bae543ea4dc83b06cfb761)

Use **Bed Type** above the instance tree in 00. The display states control visibility only. For parts lists, select a single bed. V40 is the pre-change checkpoint. Folder 90 retains the unmodified R2 assembly.

| Bed Type | Moving assembly | Flattened BOM rows at the V41 check |
|---|---|---:|
| Nonplanar Hybrid V2 | Adjustable 20, default | 1,187 |
| R2 mounts - chainless | Level 20A | 1,164 |
| Compare both | Both overlays, for visual review only | 1,395 |
| Bare chassis | Neither | 956 |

For quick visual comparisons, select **Compare both** and use the **Beds** display states. Restore **Beds - Compare both** before returning to a single configuration to clear visibility overrides.

## What stays in 00

The 27 fixed parts in 20F include the wave lid, tray, brackets, hardware, fixed ties, signal restraints and bay boot. The 27 corresponding children in the installed Hybrid instance are suppressed. The source in 20 remains intact. The controller, electronics deck, bay harness in 65, entry position, motors and Z rails are shared. The two shells in 40B replace only the long duct bodies in the installed 40 instance. The original 40 still supplies the blowers, accent covers and fasteners. Both bed options use 40B to avoid a cooling swap. Restore the original bodies only with the matching old setup.

## Moving hardware

The level 20A import is rigid at the saved Hybrid sheet height, 3.35 mm above the original R2 import. It retains the 370 and 232 mm profiles, R2 carriage mounts, GE5C bearings, moving guide blocks and screw nuts. The stock chain, alternate chain inserts, lower anchor and stock mechanical Z switch are omitted. The original plate stack, WAGO layout, Mellow sensor and seven conductors in the moving sleeve use the Hybrid level geometry. BH02 and BH04 follow revised short paths clear of the rear support. Their model lengths are 78.50 and 128.11 mm. Allow for real terminations, bend limits and strain relief. These are not cut lengths. The two bed models have independent moving geometry. Later edits to 20 do not propagate to 20A.

| Part | Quantity | Application |
|---|---:|---|
| 02 Shared cable tray | 1 | Both beds. Upper relief extended for the R2 screw heads. Retain the outer lid and both crossbar brackets. |
| 40B Duct | 2 identical | Both beds. The 12-channel outlet housing spans 192 mm instead of 232 mm. Retain the fan mounting hardware and red covers. |
| R2 chainless saddle | 1 | R2 option only. Uses the two forward rear-block screw locations and the existing tie positions. The CAD includes two M3 × 25 screws and two 12 mm spacers, Ø5.5 outside and Ø3.2 inside. Verify seating and engagement. |
| Hybrid saddle | 1 | Hybrid only. Retain the existing saddle and 10 mm spacers. |

## Level-bed calibration study

The normal print position parks the Mellow probe behind the sheet and outside normal level-bed Y reach. **20P** is a separate fit study, excluded from the printing assembly. It shows a removable arm on the two existing M3 sensor seats, two M3 × 12 fasteners, two additional inserts and the same sensor facing back on the arm with its original M3 × 18 screws. A detachable two-conductor extension is shown schematically. Connector fit, slack and routing require verification. The ball is 41 mm farther forward in this position. The CAD check used the parked toolhead mesh translated to the ball, with contact sampled from above and four sides. It excludes the rest of the gantry and the complete cable sweep. The service model is in bed-local assembly coordinates. It requires vertical clearance before fitting. Remove the calibration fixture and restore the parked sensor before printing. No firmware, homing or electrical changes were made.

## Verification and limits

At V41 the two body counts above the shared baseline were 231 and 208. The display states retained a single housing and a single duct pair. STEP solids reopened as valid. All four changed STL meshes were closed single bodies. The saved left and right duct clearance to the crossbar was 4.20 mm. The original housings intersected it. The smallest sampled spacing between the selected R2 saddle and carriage parts and the fixed cable housing was 2.48 mm over vertical offsets from −175 to +10 mm in 0.5 mm steps. These are local geometry checks, not approved travel limits. The airflow of the shorter outlets, cable flex, sleeve packing, insulation, clamp loads and print tolerances remain unverified. The BH02 model has a tight 1.58 mm minimum centreline radius. Check the actual cable specification and physical fit independently before use. The models are for unpowered fit checks with the bed supported.

Earlier H2S projects contain the previous tray and duct shapes. Use the revised meshes for those parts. No machine code is included. Raw geometry checks are in **Checks**. The STEP folder includes the changed assemblies and the service study. The original Hybrid bed remains editable in [tab 20](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/2f66a79cf1aec021b9964c3c).

Stock source from [Voron Trident R2](https://github.com/VoronDesign/Voron-Trident/tree/VTr2-20260624/CAD). See the included Voron license.
