# 60R2 · Five tethered HeatCore ALPS cartridges

**Use the existing carriage feed for the shared extruder drive.** Give each hotend its own stationary controller and permanently connected lead. The five hotends can then report temperature and run their cooling fans while parked. A tool change moves the cartridge, PTFE and flex lead together. Every electrical connector stays mated during operation.

## CAD handoff

[60R2 static harness](60R2%20-%20Chainless%20wiring.step) reuses the exact original 60 solids and colours for 68 retained routes, 37 restraints and 14 PE markers. The nine groups are at printer coordinates. The [route schedule](60%20-%20Route%20schedule.csv) also lists 15 bed and one Pi references owned by other assemblies. [Restraints](60%20-%20Tie%20positions.csv) remain at their original positions. The [removed ID list](60%20-%20Removed%20references.csv) covers the old head H01–H07, its TM19/TM20 ties and cutter M03, S01 and S10–S12. The old externally owned REFS37 cutter lead and REFS42 carriage tail are omitted from this schedule.

K01–K05 and M04 retain the original power and CAN handoff to the shared carriage. The rack service model ends exactly at M04, (−165.5, 364, −483) mm. In the illustrated T2 pose the new rear loom length to M04 is 808.36 mm. The Ø6 mm M04 run and K01 connect through the rear right corner. The original 6.5 mm modeled turn radius is a tight installation assumption. Verify it with the specified continuous-flex jacket.

The cartridge model covers wiring from the hotend, fan and sensor to the outlet at (9, 1, 107) mm relative to the nozzle. The rack owns each flexible span to the overhead guide. The five exits at Z214.55 mm are where the physical slack-management design continues. The service box, board mounting, connectors, branch protection, cable returns above the guide and rack motor/brake wiring remain proposals outside the static STEP.

## Proposed service compartment

Keep the five controller boards above or behind the enclosure, in a guarded, cooled compartment. Terminate the flex tails **after** their slack loops. Restrain both sides of each removable connector on a stationary bracket. Keep plugs out of the pulley and sliding-eye paths. The [channel table](60R2%20-%20Tool%20channels.csv) gives installed guide-end coordinates and a one-to-one mapping for continuity checks.

| Interface | Proposed implementation |
|---|---|
| T0–T4 thermal control | One [EBB36 CAN](https://global.bttwiki.com/EBB%2036%20CAN.html) v1.2 per tether, with MAX31865 populated. Each receives a protected 24 V branch. Use its own heater output, dedicated PT1000 input and fan channel. Leave its motor driver idle. Confirm actual rev and [sensor option](https://neo.bttwiki.com/en/docs/board-docs/ebb-series/ebb-36/ebb-36-hardware/). |
| Probe | The load cell feeds the small ALPS conditioner on the cartridge. Run conditioner power, return, enable and output to the assigned node through a compatible interface. Verify levels and enable behaviour against [Mellow's wiring guide](https://mellow.klipper.cn/en/docs/ProductDoc/ExtensionBoard/fly-alps/wiring/) and the selected board schematic. Use level shifting if required. Provide a separately addressable channel per tool. |
| Bus | Keep the original Octopus/carriage path. Use a second USB-to-CAN adapter on the Pi for a short linear bus through the five fixed nodes. Twist CAN-H/L and terminate only the two physical ends. [Klipper's bus checks](https://www.klipper3d.org/CANBUS_Troubleshooting.html) describe the power-off resistance test. This second static data cable is a proposed addition. |
| Tool change and rack | Give the rack its own motion driver, brake control and independent upper/lower position feedback. Reserve separate dock-presence and clamp-seated signals. Require confirmed support before unlocking, confirmed capture before retracting, and verified rack clearance before print motion. |
| Firmware | Keep one physical extruder motor on the carriage. Use five independently verified temperature loops, one per named tool. Map each fan to its own temperature. Check [heater verification](https://www.klipper3d.org/Config_Reference.html#verify_heater) on every loop. A tool-aware probe selector still needs validation. Start with T0 as the sole Z reference, and calibrate offsets for the other four. Account for [cross-controller probing latency](https://www.klipper3d.org/Multi_MCU_Homing.html). |

### Service connector

A candidate pair is the 10-position [Molex Micro-Fit 3.0 receptacle 43025-1000](https://www.molex.com/en-us/products/part-detail/430251000) on the supply side and [43020-1001 plug](https://www.molex.com/en-us/products/part-detail/430201001) on the cartridge tail. The [housing drawing](https://www.molex.com/content/dam/molex/molex-dot-com/products/automated/en-us/salesdrawingpdf/430/43020/430200601_sd.pdf) covers the 43020 family. Match contacts to conductor and insulation diameters, plating, crimp tooling, ambient temperature and the number of loaded circuits. Check the selected partners against Molex drawings before buying. Label both halves T0–T4 and prevent cross-mating using separated, captive harness lengths or mechanical keying. Disconnect only after isolating power and cooling the tool.

| Wires per cartridge | Function | Routing check |
|---|---|---|
| 2 | Heater supply and switched return | Use high-flex current-rated conductors, independently protected per branch. |
| 2 | PT1000 pair | Dedicated twisted sensor pair, away from heater PWM. Measure assembled lead resistance and check cold reading. |
| 2 | Heatsink fan supply and return | Two-wire fan assumed. Fan operation must continue during parking and cooldown. |
| 4 | ALPS supply, return, enable and output | Keep this low-level group away from motor and heater wiring. Verify signal behaviour before allowing Z moves. |

This is a ten-conductor allocation. Terminal numbers require the mating-face drawings, actual crimp parts and a continuity fixture. A tachometer fan or 4-wire RTD increases the count. **Ø4.9 mm is an unproven bundle allowance.** The sliding eye is Ø6.36 mm, leaving 0.73 mm nominal radial clearance for this envelope. Test the full cable with jacket and repeated bending before freezing the boot or comb. The eye passes the cable only. Pre-thread before crimping or use a split guide. The [HC4 repository](https://github.com/Mellow-3D/HeatCore-4) quotes a 1.5 m mainboard lead, while generic ALPS documentation mentions 2 m. Confirm the actual kit.

## Power and bring-up

Assuming each [60 W HeatCore](https://3dmellow.com/products/heatcore-4-uhf-alps-hotend) is the 24 V version, one heater requires 2.5 A. Active plus next tool totals 120 W and 5 A. Five heaters at full demand draw **300 W and 12.5 A** before fans, electronics or motion. Confirm each cartridge rating. The modeled [LRS-200-24](https://www.meanwell.com/Upload/PDF/LRS-200/LRS-200-SPEC.PDF) is rated 211.2 W, shared with the existing printer. Keep the five thermal channels on a separate protected 24 V supply. A 20 A, 480 W class supply provides a starting budget for the thermal subsystem pending actual loads, inrush, temperature derating and independent shutdown design. The existing K04/K05 pair serves the carriage only.

1. With heaters disconnected, verify tool identity, channel isolation, sensor response, end positions and fan direction. Keep heater power physically isolated during firmware flashing. [BIGTREETECH documents a DFU heating issue on v1.1](https://global.bttwiki.com/EBB%20Series.html).
2. Confirm worst-case current, connector temperature rise, wiring protection, ground references, strain relief, supply isolation and an independent means of removing heater power on fault. Have a qualified person review the mains and protective circuits before commissioning.
3. Confirm each temperature channel follows its own heater and each parked fan functions before allowing any scheduled preheat. Start with one active tool and one next-tool preheat. Preserve independent protection if commands request all five. Verify that uncertain tool identity, a missing sensor, an unexpected dock state or lost communication inhibits heating and motion as appropriate.
4. Validate cold carry, full travel, tether take-up, pressure-trigger repeatability, hot parking, cooldown, and loss-of-power behaviour. The geometry and allocation provide no electrical certification or functional safety assessment.

## Static file check

The revised STEP reopened with 119 valid solids. A second comparison matched the original and revised part IDs. Only the 14 listed references were removed. Axis-aligned bounds and volumes of all retained bodies agreed within 0.000001 mm and 0.000001 mm³ respectively. Moving equipment needs a separate clearance check.
