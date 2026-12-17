# Trident R2 · Standard extruder fit study

[Printer V25](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/v/581268f4d359690614a8ed2c/e/7c2549967772bf2b64bf8297) · [Original drive audit](../V25%20extruder%20review/Drive%20audit.md) · [48 placements](Placement%20screen.csv) · [359-position Nebula withdrawal](Nebula%20sweep.csv)

**Best candidate for a direct drive trial — one rear-facing Nebula on each tool.** The feed path stays gripped during handoff. A continuous motor cable removes the need to engage a rotary coupling or motor contacts. No standard assembly passed the existing upper geometry in the tested placements. The Onshape assembly is unchanged.

## How the screen was run

I used the V25 local packaging meshes, with the nozzle as the origin, positive Y toward the rear of the printer and Z up. I aligned the donor inlet and outlet axis with the HC4 filament axis and removed the shared motor, rotary coupling, gear case and cartridge drive from consideration. I kept the CPAP fork and arc ducts, receiver body, stationary closed latch geometry, centre cradle, crossbeam and upper lift shaft as separate obstacles. The shaft test is for the raised 198 mm position. The approach columns check the arc ducts every 2 mm from 0 to 64 mm of Y withdrawal, including identical extruders one pitch to either side. Mesh intersections are recorded as overlaps. A clear cell only covers that pair and those poses.

I tested each extruder at four quarter turns and at base heights of 74.5, 85 and 95 mm. The existing centre guide ends 74.5 mm above the tip. The higher placements are exploratory spacers. All 48 hit the upper Y manifold. At the original height only the Nebula avoided both arc ducts through pickup and beside the neighbouring tools. At 95 mm the sideways Sherpa Mini also avoided the arcs, with other conflicts remaining.

| Reference geometry, motor rear | Width × depth × height in mm | Existing base, lower arc ducts |
|---|---:|---|
| [BIQU Nebula](https://global.bttwiki.com/Nebula.html), DownDraft V4 reference body in the local Trident project | 38.1 × 54.9 × 51.9 | Clear |
| [Sherpa Micro](https://github.com/Annex-Engineering/Sherpa_Micro-Extruder), Release 2 rev 1 | 50.1 × 46.4 × 43.1 | Interference |
| [Sherpa Mini](https://github.com/Annex-Engineering/Sherpa_Mini-Extruder), Release 2 rev 1 | 54.6 × 46.4 × 45.6 | Interference |
| [Orbiter 2.0](https://www.orbiterprojects.com/orbiter-v2-0/), manufacturer mockup | 59.0 × 49.5 × 46.9 | Interference |

These are model bounds including the motor and represented tension adjuster. I selected the short Sherpa housing and lever, omitted alternative extensions and excluded protruding Orbiter mount screws. Cable exits, plug shells, hand access and opening the idler need additional space. Confirm the purchased revision against its dimensions and mounting face. The Nebula model has four underside hole centres in a 19 × 10 mm rectangle at X ±9.5 and Y 2.23 and 12.23 mm. Check the thread, usable depth, screw access and axis position on a sample.

## What fits, and what needs redesign

The detailed test moves the carriage straight back 89.251 mm in 0.25 mm increments plus the endpoint. It checks the extruder at X 0 and the two neighbours at X ±60 mm relative to the carriage. Values are minimum mesh distances in mm. Zero means contact or overlap.

| Pair | Left neighbour | Centre tool | Right neighbour |
|---|---:|---:|---:|
| Nebula and unchanged lower arc ducts | 1.41 | 5.38 | 2.13 |
| Nebula and current upper manifold | 2.57 | 0 | 2.58 |
| Nebula and manifold moved 6 mm rearward | 2.64 | 2.63 | 2.64 |

The rear-facing Nebula also clears the existing centre cradle by 5.60 mm and the front crossbeam by 24 mm in the docked pose. Its body intersects the receiver, spine, closed latch and heatsink fan yoke hardware. A redesign must restore the upper locating contact, latch and dock studs on a rigid carrier. Keep the extruder and strain relief on the fixed side of the ALPS sensor and allow the sensing side to move freely. Check for probe bias with the filament loaded and with different tube positions.

| Trial lift travel in mm | 198 | 197 | 196 | 195 | 194 | 193 |
|---|---:|---:|---:|---:|---:|---:|
| Nebula body to common shaft at top of lift in mm | 0 | 0 | 0.92 | 1.87 | 2.84 | 3.81 |

The manifold shift disconnects the existing interfaces. Redraw the two transitions, reconnect the hose and repeat the flow check. A 194 mm lift would need a revised high stop, sensing and clearance checks for the entire raised rack. Neither adjustment was applied to V25. The 1.41 mm gap has no allowance for rack skew, bending, assembly tolerances or leads.

## What to test first

1. Fit one complete drive with a continuous guide down to the HC4. Test feed and reversals under load with the motor directly connected. At 40 mm³/s and 1.75 mm diameter, feed speed is 16.63 mm/s. BIQU's 51.75 mm rotation distance and 11.25 to 1 reduction imply about 217 motor rpm. This is a test point. Actual melt capacity, torque margin and slip remain unknown.
2. Use a neighbouring dummy with a real cable and PTFE bend. Fit the upper manifold, recheck pickup, withdrawal and XY extremes, then check full rack travel with representative masses. BIQU rates each extruder at 143 g. Five add 715 g gross, equivalent to about 0.045 N·m gravitational torque on a 20-tooth, 2 mm pitch shared pulley shaft before friction, acceleration, rack weight or any credit for removed parts. Verify holding, braking and retention.
3. Record repeated docking offsets, probe trigger spread, motor reversals and delivered filament before and after swaps. Keep the fan running as required for parked preheat and validate independent heater protection. Prove one tool and a dummy, then two adjacent live tools before committing to all five.

This geometric comparison excludes new brackets, flexing leads, thermal behaviour, airflow performance, latching loads and the complete printer motion envelope. It does not establish a reliable tool-change rate.
