# 39F M3 · Dual 4010 fixed stop

Select **DownDraft → Dual 4010** in [00 Trident R2 Main](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/e1fc7d536dc0dd2fdafa8b66) and choose the named view **39F - Dual 4010 stop, front left**. Expand the 30B folder to see the head, 42B braid and guides, and the stop. The group mate **39F Dual 4010 stop to chassis** holds the stop on the front-left 2020. The [39F Part Studio](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/81d8d381906ce45e2f0b6958) lives in **30 DownDraft - Part Studios**. It contains five imported solids.


## Print one bracket

[H2S ASA project](39F%20M3%20-%20H2S%20ASA.3mf) · [STL](39F%20M3%20-%20print%20one.stl) · [Bracket STEP](39F%20M3%20-%20bracket.step) · [Installed STEP with fasteners](39F%20Dual%204010%20-%20fixed%20stop.step) · [Parametric source](39F.py)

The flat underside faces the plate. The STL measures 27 × 51.2 × 36 mm. The installed STEP uses the printer datum and contains two fastener pairs. Only the bracket is printed. Running 39F.py with CadQuery 2.8.0 regenerates both STEP files and the STL locally.

Bambu Studio 2.9.2.65 reopened and sliced the H2S project with a 0.4 mm nozzle, 0.20 mm layers, five walls, 35% gyroid, ASA in slot 1 and no supports. It estimated 10.02 g and 1 h 03 min total. The slice returned code 0 with a blank plate warning. Its console flagged T65535 in the H2S end sequence. Check the printer profile and end sequence in Studio before printing. The project omits printer sound commands. No machine G-code is included.

## Fit and verification

- Use two M3 × 10 socket-head screws and two M3 drop-in T-nuts for the 6 mm slot. The countersunk-looking pockets have flat seats for socket heads. Check the actual slot and screw engagement. Each screw projects 5 mm beyond the mounting face. Nut geometry and threads are simplified.
- Mount on the inside of the front-left upright with the triangular brace above the arm. The screw axes are 21.5 mm apart. The nominal bottom sits 6.94 mm above the idler. Align the wide face to the original lever tip. The lever slides across that face during rotation.
- Fit **one** stop system at a time. Physically remove 39F before using CPAP because the left duct crosses it. Selecting a CAD option does not change the installed hardware or the firmware.
- With the printer unpowered and bed supported, check the approach, lever return, fasteners, cable path and actual cutting stroke by hand. Approach from the right at the front, move rearward to press, release fully toward the front, then leave to the right. Reserve at least the proposed 8 × 22 mm front-left corner for the cutter during all other travel, including homing, recovery and parking. Confirm the real limits before powered motion.
- The [77 CAD samples](Contact.csv) use a trial 19° lever rotation and 9.92 mm of rearward travel after contact. The modeled side entry gave 3.08 mm lever clearance. The nominal contact point stays on the flat through the full trial arc. The CSV uses the nominal left bed edge as its X datum. These are geometric checks only. Printed tolerances, load, spring return, wear, flexible lines and actual filament separation require bench testing. No machine motion commands are provided.

