# Crossbow · Four mounted options

[Live comparison in Trident Main](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/a8c6b30160f12794047621e8) · [Saved V15](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/v/7fc6e6ca4053839214b591fa/e/a8c6b30160f12794047621e8) · [Watch all four move](Four%20cutter%20mechanisms.mp4)

![Four mounted options with their contact pins lowered](Mounted%20comparison.png)

**Prototype A first.** Its straight pin has a dedicated bearing for side load. It removes nine modeled bodies from D and matches D's nominal entry clearance. The next test is whether the collar stays put and the long pin slides freely under load. Keep D installed until that test succeeds. If quick assembly matters more than linear travel, C is the alternative to test next.

## Inspect the comparison

Select **Front** or the named **A-D | Side by side** view in tab 38. The same letters are engraved on the four short rail fixtures. Double-click **Compare cutter cycle 1**. At **0** the pins are parked. At **50** they have dropped 13 mm. At **100** the cutter references move rearward and each red lever has turned 19° toward the front. Intermediate values are available. To see the drive links, check **Hide cutter and duct sections** and rotate the model. Cancel the preview to leave the saved display at 50.

Each station includes the dock and its fasteners, a 2020 rail section, the original Crossbow lever, its pivot screw, a cropped pivot seat and the nearby CPAP wall. The last five bodies per station are comparison fixtures. They represent the installed interface without duplicating the entire toolhead. No changes were made to the installed dock, wiring, ducts or printer assembly.

## What changes between stations

| Dock | Modeled parts | Servo rotation for 13 mm lift | Smallest sampled gap during lowering | Main trade-off |
|---|---:|---:|---:|---|
| [A · Guided pin](Bench%20parts/A%20-%20Single%20pin.step) | 18 | 45.7° | 0.88 mm | A single 50 mm pin slides through a 22 mm bearing. Check collar retention, spring return and binding. |
| [B · Direct horn](Bench%20parts/B%20-%20Direct%20horn.step) | 12 | 43.8° | 0.79 mm | Fewest pieces. The horn and gearbox carry the contact load. The lower mount is close to the belt idler. |
| [C · Pivot with stop](Bench%20parts/C%20-%20Pivot%20stop.step) | 15 | 83.5° | 0.66 mm | A slotted rocker rests on a stop. Check that the stop seats before loading the lever and that the slot runs freely. |
| [D · Installed V14](Bench%20parts/D%20-%20V14%20twin.step) | 27 | 45.7° | 0.88 mm | Two guides and two return springs. The largest parked clearance margin of the four. |

![Drive-side view with the head references hidden](Drive%20faces.png)

Counts are per modeled solid, including the common MG90S envelope, screw and spline references. A–C use simplified ear screws. D retains its existing M3 washer clamps, heat-set inserts and T-nuts. The difference includes the mounting hardware. See [parts by station](Parts%20by%20station.csv).

## What was checked

The swept docks were compared with the same 30A head geometry. Lowering was sampled at 0.25 mm intervals. The conservative parked clearances across the nominal 250 × 250 mm area were approximately 0.74 mm for A, 0.81 mm for B and C, and 1.01 mm for D. These are bounds from triangle envelopes, separate from the lowering gaps in the table. Interference was also checked between the moving links and their brackets at multiple pin heights.

All four use the same Ø3 mm pin contact datum. The [contact sweep](press.csv) has 77 positions per mechanism. Initial contact occurs at about 1.27 mm of rearward movement. The illustrative 19° press ends at 10.62 mm total movement from entry. The animation interpolates that motion. The approach uses the V14 entry position close to the front-left travel limit. Verify actual reach, installed tolerances, wiring, metal thickness, drive torque, side load, positive return and real cutting travel. Spring shapes are illustrative. No machine commands or physical performance claims are included.

## Files

The [comparison STEP](38%20Crossbow%20-%20four%20mounted%20options.step) contains the complete 92-body review fixture. The four STEP files under **Bench parts** have the comparison fixtures removed and use the common printer coordinates at the deployed position. Use them one at a time. They are fit studies.

The [motion control](Source/38A%20Crossbow%20comparison%20motion.fs) is stored in Onshape tab 38A. It uses bounding-box centers from the comparison import. The **Source** folder includes the CadQuery generators and trimmed reference geometry. From that folder, run **layout.py** with CadQuery, NumPy and trimesh to regenerate the comparison. Run **genfs.py** after geometry changes to update the identifiers in the control. Review the kinematics separately if any axes or strokes change.
