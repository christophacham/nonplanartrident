# MultiHead Zero · Trident R2 250

The Mellow sensor attaches to the free right-hand end of the moving G extrusion beside the three-port WAGO holder. The keyed rail adapter bears against the rear end of the profile. Install the recessed rail screw before fitting the sensor. The red stay is a separate underside print. It supports the white and black conductors under the rail.

## Fit prototype

The user's Mellow drawing gives the body as 20 × 17.2 × 22 mm with 23 mm above the body, 13 mm between side fasteners and a 16 × 10 mm top pattern. The stated sensor mass is 27.3 g. The model assumes a 10 mm ball, a centred shaft, side holes halfway up the case, a 3.3 mm counterbore depth and an indicative XH exit. Measure the actual unit, recess, seat height and plug before fitting. The assembly uses simplified metal hardware and an installed insert envelope. Verify that the heads seat, screw tips clear the extrusion and the probe cannot move relative to the bed.

| Location | Modelled hardware |
|---|---|
| Rail adapter | One M3 × 8 socket screw with one 2020 M3 slot nut, plus integral registration key |
| Mellow body | Two M3 × 18 socket screws and two M3 heat-set inserts, 5 mm OD × 4 mm long. The print uses 4.1 mm pilot holes. Check on a coupon with your inserts. |
| Signal stay | One M3 × 10 socket screw, 1 mm washer, M3 slot nut and two 3 mm ties |
| Signal return | Two 2.5 mm bundle wraps, one existing deck restraint HX442 and a two-conductor lead |

## Route review

White MZ1 and black MZ2 run from the normally closed switch, across the stay and through the moving bed sleeve to the fixed bay boot. The controller-side paths in 67 and 68 start at that boot and end at the keyed plug at STOP6. These are consecutive parts of one pair, with no additional connector required at the boot. The front 5 V supply, the existing probe and sensorless XY are unchanged.

The CAD reserves PG14 and GND on the regular BIGTREETECH Octopus V1.1. Verify the board revision, free input, DIAG jumper state, actual header orientation, switch continuity and Klipper configuration on the physical printer. The third position is unused. The purchase shown is the no-plug version, so confirm the mating plug and crimp contacts. No firmware or homing macro has been changed. The route is a geometric study and assumes 1 mm outside diameter per insulated lead. The sleeve is a shared outer envelope, with the inner paths modelled inside it. The space calculation does not approve bundling the signal pair with heater wiring. Have mains isolation, insulation ratings, restraint, protection and motion checked before energising. Do not use CAD distances as wire cut lengths.

## Motion checks

The nominal level ball centre in assembly coordinates is (−169.4, 296.5, −267.0) mm. This is beyond the normal rear reach when the bed is level. An 18° rear-up study at heading 270° puts the ball at X −169.4 and Y 262.9, inside the nominal XY window. Local rigid head tests used upper-sphere contact, as equator-height side approaches could connect with the heater assembly first. The sample is a pose study only. These numbers are assembly coordinates and must never be copied into printer commands. Bench-check the ball size, switch response under tilt, magnetic seats, heater block, nozzles, printed object, filament path and actual travel before developing or running a routine. A protruding ball adds a keep-out behind the plate.

The rear-arm sweep uses 10,801 discrete orientations from level to 30°. It is a conservative bound including the earlier bracket envelope and the revised keyed attachment. The CAD check does not establish clearance for every moving part at every machine pose. See the CSV for individual samples. The three-port holder was checked separately against its existing 17-part STEP source.

## Sources and rebuild

The mechanical source is in Source. Rebuild the mount with CadQuery 2.8, NumPy, scipy, trimesh and python-fcl by running `python rebuild.py` inside Source. Only the two STL files are printed. The STEP file is an installation reference in the level datum. The separate signal wraps in that STEP are stationary in the bay.

- [Mellow MultiHead Zero product](https://3dmellow.com/products/mellow-multihead-zero-high-precision-xyz-nozzle-offset-calibration-tool-probe-for-idex-stealthchanger?VariantsId=13205)
- [Manufacturer installation example](https://ueeshop.ly200-cdn.com/u_file/UPBE/UPBE311/2607/28/products/a7e49e1bc5.jpg)
- [Voron R2 bed-frame reference, page 185](https://raw.githubusercontent.com/VoronDesign/Voron-Trident/VTr2-20260624/Manual/Assembly_Manual_Trident.pdf#page=185)
- [Octopus pinout](https://github.com/bigtreetech/BIGTREETECH-OCTOPUS-V1.0/blob/master/Hardware/BIGTREETECH%20Octopus%20-%20PIN.jpg)
- [Octopus V1.1 firmware pin reference](https://github.com/Klipper3d/klipper/blob/master/config/generic-bigtreetech-octopus-v1.1.cfg)

## Final check

The loaded 221-413 holder on the right forced a shorter keyed adapter. The minimum measured gap to that 17-part assembly was 1.16 mm. The conservative moving rear arm minimum was 2.81 mm and 12.21 mm at the 15° saved pose. The H2S project sliced together without support. Bambu Studio estimated 4.87 g and 36 min 53 s including preparation. Check material, bed adhesion and insert fit before printing. No machine code is included.

[Sensor close-up](Probe.png) · [Signal routing underneath](Signal.png)

The images are cropped cutaways rendered from the final Onshape export in the bed's local frame. The printer frame and Z supports are hidden. A contact in the mesh screen can also mean faces are seated against each other, fasteners touch mating hardware, or cable envelopes meet their terminals. The exact solid check found no positive overlap with the 413 kit. Allow for print and hardware tolerances.

| Wire | Sensor and stay | Inside moving envelope at saved pose | Fixed bay | End |
|---|---:|---:|---:|---|
| MZ1 · white | 146.6 mm | 587.9 mm | 332.7 mm | PG14 |
| MZ2 · black | 138.8 mm | 569.0 mm | 313.5 mm | GND |

The 14 mm moving stay boot and 7.2 mm bay boot are additional to the three distances shown. Treat these as routing references only. Both wires are assigned to the NC switch. Verify the contact arrangement on the unit before connecting it.
