# Trident R2 250 · Chainless wiring

[Open the Main printer](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/e1fc7d536dc0dd2fdafa8b66) · [Isolate wiring in 3D](Wiring.html) · [Open 60 in Onshape](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/8d002c0dd85d51976ced0e54)

**Use this layout for routing and cold fit checks.** The 230 V branches, distribution points, blower drivers and connector envelopes still need engineering verification. Keep the printer unplugged during fitting. The CAD does not establish electrical protection, conductor ratings or safe operation.

## Find the wires

In the 00 assembly, press **Shift + 6** for the bottom view, then open **Display states** in the toolbar. The states include the existing bed wires, internal cutter lead, SHT36 umbilical, Pi cable references and heater stubs. They leave the CPAP hose, fixed brackets and clips in place.

| Display state | What you see |
|---|---|
| 01 - Wiring on | One Pi USB data connection, the new harness and existing wired references |
| 02 - Wiring off | The same mechanical printer with its electrical paths hidden |
| 03 - Wiring and all four USB fit models | Three extra 5 mm USB jackets to check clearance in the skirt |

The eye beside **60 Chainless wiring** controls just the new harness. In the [offline viewer](Wiring.html), choose **Bay**, **Whole**, **Toolhead**, **Rear** or **Pi**. Use **Only** to isolate a group or search by the ID in the [route schedule](Route%20schedule.csv). The viewer contains a simplified hardware backdrop. The original CAD bodies remain authoritative. The 160 lines in the viewer include wraps and color markers.

## Follow the harness

| Location | Model references and route |
|---|---|
| Front supply and screen | P01–P02 reserve the RS-25-5 feed to the Pi 5 header power and return area. P03–P04 branch separately from that supply to display J1. P05 is the display ribbon centerline. The stock display GPIO plug would occupy the same header positions. No power feed enters the Pi USB-C port. |
| USB and CAN | REFS52, PU1 and PU2 form one USB data path to the Octopus V1.1. With compatible Klipper bridge firmware, K02/K03 carry CAN-H and CAN-L from its RJ11 to the rear breakout. K04/K05 reserve a separate 24 V pair. K01, M04 and REFS42 continue as the toolhead umbilical. A second USB lead to the SHT36 is unnecessary in this arrangement. |
| Toolhead and bed | H01–H07 show local heater, sensor, 2510 fan, carriage sensor and extruder motor routes. The bed keeps the moving T-frame loop, existing left two-port WAGOs and independent thermal cutoff. The optional 221-413s remain empty. B01/B02 continue the bed sensor pair to TB. |
| Front and rear drives | M01/Z0 and M02/Z1 route the B and A looms from the rear posts. Z2, Z3 and Z4 are the front left, rear and front right lift runs. These are route IDs. The controller labels are MOTOR2_1, MOTOR3 and MOTOR4 respectively. Sensorless XY omits both mechanical switch harnesses. |
| Fans and cutter | FL1–4 and FR1–4 go to the manual bay controller area. V01/V02 reserve its input. M06–08 and F00–02 bring the side blowers and Eco to the driver area. F10–12 show provisional Octopus control routes. E00/E01 reserve a separate driver feed. Servo REFS37 joins M03 and S01. S10–12 reserve the regulated interface and signal. |
| Electronics deck | D01–04 are the Octopus main and motor supply pairs. D10–12 reserve distribution and the DC common link. A01–04 and A10–36 cover inlet, switch, distribution, supplies, frame and bed power. C01/C02 are the relay control pair. The schematic references and color key are in the [source notes](Sources.md). |

## Restraints and clearance

The [tie table](Tie%20positions.csv) lists 39 nominal locations. The two internal front loops fit the 51C channels. TU2 is next to the active USB lead. TU1 reserves the outer position for expansion, so omit that physical tie if empty. TLF1 and TLF2 pass through the printed exhaust bridges on 02. TD130 and TD276 use the center pair. Feed those ties before installing the PSU. Other collars show where to group the bundle. Confirm deck, rail or clip attachment and locking-head access on the physical printer. Leave moving spans free.

The SHT36 tail sits above solid material. The fixed extension turns across the rear and enters at the existing right corner. The servo and B loom use the left return. The model keeps the deck and skirt profiles unchanged. The 133 new bodies include 80 runs, 39 restraints and 14 yellow PE identification bands. All reopened as valid solids. The final pairwise check found no positive-volume overlap above 0.00005 mm³ between these new bodies. The four bridge loops and both front loops cleared their respective printed parts. The spare Pi tie has about 0.11 mm nominal clearance to the closest 5 mm cable in the four-port view.

**Check the rear corners before cutting cable.** The compact CAD turns include approximately 2.8 mm centerline radius on the servo drop, 6.5 mm on the SHT36 rear turn and 2.3 mm at the Eco drop. Real jacket bend limits may require starting a turn earlier or opening more space. Check the actual protected entries and full XY, lift and tilt travel with power isolated. The new harness represents the parked pose. The local head routes and fixed bay continuation do not flex automatically. The existing bed feature retains its lift and tilt behavior.

## Before energizing

- Verify the combined Pi, screen and accessory load against the actual 5 V supply. The [RS-25-5](https://www.meanwell.com/Upload/PDF/RS-25/RS-25-SPEC.PDF) has a shared 5 A rating. Check the header connector, return, fuse, voltage drop and [Pi 5 peripheral budget](https://www.raspberrypi.com/documentation/computers/raspberry-pi.html#typical-power-requirements). The depicted header landing is a space reservation. It does not establish a single contact’s current capacity. Use the dedicated [5 V power contacts](https://www.raspberrypi.com/documentation/computers/raspberry-pi.html#gpio), never a GPIO signal.
- Check the 24 V supply budget, fan and driver ratings, CAN termination, USB 5 V isolation, servo supply, actual board revision, wire identification and connector keying. The blower routes reserve control and driver interfaces. They do not authorize direct blower loads on fan headers. Verify the actual SHT36 socket map, sensorless driver diagnostics and firmware.
- Have a qualified person verify the inlet, switching and fusing, protective-earth bonds, independent bed protection, covered terminals, mains separation and strain relief. The installation still needs real protected distribution hardware and an approved terminal layout. Several paths end at reserved connection areas. Never infer a terminal’s function from its CAD position or color alone.

## Files and changes

[60 Chainless wiring.step](60%20Chainless%20wiring.step) contains the new group at the common printer origin. Tabs 20, 37, 42 and 52 own the original cable segments. [Upper route notes](Upper%20routes.md) list the physical handoff points. The CSV coordinates are in installed millimeters with X right, Y rear and Z up. Lengths exclude service, termination and installation allowance. Cable diameters are fit envelopes.

The Onshape group uses an imported STEP and a native **TU1 - Pi cable clearance** adjustment. The supplied STEP already incorporates that 0.26 mm adjustment. Do not apply it twice. To revise paths locally, edit [Source/Controls.json](Source/Controls.json) and run [Source/rebuild.py](Source/rebuild.py) with Python 3.12, CadQuery 2.8, NumPy and SciPy. The script writes a new STEP and centerline data in its own directory. Recheck routing, bend limits and restraints after editing. Existing assembly references are separate from this rebuild.
