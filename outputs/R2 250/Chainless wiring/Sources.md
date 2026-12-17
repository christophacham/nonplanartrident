# Trident R2 250 · Wiring reference

[Open the 3D wiring view](Wiring.html) · [Open the printer in Main](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/e1fc7d536dc0dd2fdafa8b66)

**This is a routing study.** The lines show where to allow space. Verify every connector, polarity, fuse, cable rating and strain relief on the actual machine. Keep mains disconnected during fitting. Have a qualified person check the 230 V circuit, insulation, protective bonds and independent bed thermal protection before use. [Voron R2 manual, pp. 238–246](https://raw.githubusercontent.com/VoronDesign/Voron-Trident/main/Manual/Assembly_Manual_Trident.pdf#page=238)

## Read the colors

| Route | Identification |
|---|---|
| 230 V and bed heater | Brown line, lighter brown switched line, blue neutral. Green with yellow markers denotes a **single green/yellow protective earth conductor**. |
| Power and control | Red positive, black return. Read **+24 V** or **+5 V** in the route name before tracing a red wire. Protective earth and DC return have separate functions. |
| Temperature and motion | Green thermistor pairs and black stepper looms. Sensorless XY omits the stock switch leads. The [R2 illustrations, pp. 243–268](https://raw.githubusercontent.com/VoronDesign/Voron-Trident/main/Manual/Assembly_Manual_Trident.pdf#page=243) show circuit groups. Confirm the actual motor winding pairs. |
| SHT36 V3 | Red +24 V, black 0 V, yellow CAN-H, white CAN-L. [Mellow](https://mellow.klipper.cn/en/docs/ProductDoc/ToolBoard/fly-sht36/sht36_v3/notes/can/) also supplies green CAN-L. Check the cable markings. |
| Sleeves, ribs and USB | Graphite jackets, colored bands and USB colors identify paths in CAD. Trace the cable by its label. A band or sleeve gives no pin assignment. |

## Follow the endpoints

The [R2 manual, p. 249](https://raw.githubusercontent.com/VoronDesign/Voron-Trident/main/Manual/Assembly_Manual_Trident.pdf#page=249) illustrates a Spider. This build follows the [Voron Octopus guide](https://docs.vorondesign.com/build/electrical/v1_octopus_wiring.html) and [BTT pinout](https://github.com/bigtreetech/BIGTREETECH-OCTOPUS-V1.0/blob/master/Hardware/BIGTREETECH%20Octopus%20-%20PIN.jpg).

- **Bay and bed.** Separate 24 V runs from the [LRS-200-24](https://www.meanwell.com/Upload/PDF/LRS-200/LRS-200-SPEC.PDF#page=4) supply main and motor power. HE1 is the SSR control pair. The 230 V heater uses the relay load side and thermal fuse. BED_POWER and BED_OUT stay unused. TB is the bed thermistor. Check earth continuity to both supplies, frame, metal bed and applicable exposed metalwork. Verify the actual SSR markings and Klipper output behavior with heaters disconnected.
- **Motion and fans.** MOTOR0 B left, MOTOR1 A right, MOTOR2_1 Z front left, MOTOR3 Z rear, MOTOR4 Z front right. XY uses sensorless homing. Confirm the driver diagnostics and firmware before motion. The manual control serves the four bay fans. Octopus commands the side blowers and Eco. Verify the driver interface, fan voltage and current limits. A control line does not establish motor power capacity.
- **Pi and toolhead.** The front [RS-25-5](https://www.meanwell.com/Upload/PDF/RS-25/RS-25-SPEC.PDF) shares its 5 V output between the Pi 5 power header and the [Touch Display 2](https://www.raspberrypi.com/documentation/accessories/touch-display-2.html) J1 branch. The DSI ribbon carries display data. The supply’s 5 A rating matches the [Pi 5 recommended supply capacity](https://www.raspberrypi.com/documentation/computers/raspberry-pi.html#typical-power-requirements). There is no extra rated margin above that budget. Check the combined peak load, cable voltage drop and temperature derating. A header feed alone does not establish the higher [USB current limit](https://pip-assets.raspberrypi.com/categories/685-app-notes-guides-whitepapers/documents/RP-009856-WP-1-USB%20Power%20delivery%20on%20Raspberry%20Pi%205.pdf#page=8).
- **One USB link** runs from Pi to Octopus in [USB-to-CAN bridge mode](https://www.klipper3d.org/CANBUS.html#usb-to-can-bus-bridge-mode). The RJ11 carries CAN to the SHT36 V3 with separate 24 V power. Keep H and L twisted together and verify [termination at both ends](https://www.klipper3d.org/CANBUS_Troubleshooting.html#verify-can-bus-wiring).

## Chainless fit

Secure fixed runs at the deck and frame. Leave the bed return and toolhead sweep free to flex. Check the full XY envelope, Z travel and bed tilt with power isolated. Check for pulled connectors, pinching, sharp bends and rubbing against the CPAP hose, belts or panels. Allow service slack beyond the modeled path lengths.

The [R2 manual, p. 139](https://raw.githubusercontent.com/VoronDesign/Voron-Trident/main/Manual/Assembly_Manual_Trident.pdf#page=139) allows an umbilical. [DownDraft](https://github.com/VoronDesign/voron-downdraft) provides toolhead strain relief. [GalvanicGlaze’s Trident guide](https://github.com/GalvanicGlaze/Voron_Mods/tree/main/Trident%20Bowden%20tube%20PTFE%20guide) illustrates CAN supports and tie holes. [Legacy Fork](https://github.com/nhchiu/Legacy-Fork#features) demonstrates a chainless Trident 250 derivative with a different gantry. The [LDO Trident Rev. D guide](https://docs.ldomotors.com/en/voron/voron-trident/wiring_guide_rev_d) provides a comparison for bay cable management.
