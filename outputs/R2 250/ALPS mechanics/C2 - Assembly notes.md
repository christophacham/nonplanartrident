# C2 · HeatCore 4 UHF Lite ALPS cartridge

This bench study uses millimetres with the nozzle tip at (0, 0, 0), positive Y toward the carriage and positive Z toward the PTFE tube. The full STEP contains the [Mellow HC4 sensor-equipped hotend](https://github.com/Mellow-3D/HeatCore-4), carrier, passive feed wheels, controller, fan and local lead routes. The smaller STEP isolates the carrier and leads for fit work. The GLB is a visual reference in metres, with the same orientation. The mesh index records all bounds in millimetres.

## Load path and fit

The hotend and fin pack load the ALPS force ring. Its upper plate seats at Z65 against the turquoise bridge. Four M2.5 screws run down through the bridge on an 11.314 mm square. The bridge bolts into the rear spine, which registers on three Ø5.1 mm balls. The fan yoke attaches to the feed casing and leaves the fin pack and force ring free. The short PTFE guide above the force ring stops at Z65.35 to leave a nominal 0.35 mm gap. Avoid a rigid cable tie across this joint. A stiff wire can preload the probe even when the solids clear.

[Manufacturer dimensions](https://ueeshop.ly200-cdn.com/u_file/UPBE/UPBE311/2604/14/photo/8.png) give 65 mm for the ALPS hotend and 56.8 mm for the plain version. A plain HeatCore needs an 8.2 mm change to the stack. The standard plate in this assembly assumes the ALPS version.

| Feature | Nominal location | What to check |
|---|---|---|
| Lower datum balls | X ±9, Y 17.90, Z 32 | Retention, clearance to receiver rollers and preload |
| Upper datum ball | X 7.50, Y 17.90, Z 96 | Bonded seat depth and accumulated nozzle offset |
| Drive dog | X −5, axis along Y, Z 87 | Socket bottom at Y 15.25, open face Y 17.30. The hex circumscribed diameter is 8.9 mm. |
| Dock studs | X ±10, Z 97 | Ø5.9 heads from Y −21 to −19, Ø3.8 shanks behind them |
| PTFE outlet | X 0, Y 0, Z 107 | Nominal Ø4 tube, release-ring access |
| Loom outlet | X 9, Y 1, Z 107 | Ø4.9 boot bore. Test strain relief and travel under full tension. |

## Bench assembly order

1. Check the real force ring's threaded depth, hole pitch, seat and nozzle projection. Hold the hotend by its upper plate. Fit the bridge with four M2.5 × 6 socket screws from the top. Its 0.70 mm counterbores leave 3.55 mm to the mating face, giving 2.45 mm nominal engagement. Inspect the bottom ends before installing the guide and gearbox.
2. Attach the bridge and gearbox to the spine with five rear-facing M2.5 × 5 socket screws. The counterbores leave shallow shoulders. Assess bearing stress and thread engagement before making the part. Fit the balls only after the screw and roller clearances are established.
3. Assemble the shafts, wheel pair, dog and front cover. The wheel profiles illustrate the drive layout. Bench-test a real bearing, sprung idler, hob and dog stack before releasing the housing. The stud retention, bonded datum seats, collet and boot anchoring still need detail work.
4. Attach the aluminium fan yoke from the front with two low-head M2 × 10 screws through the trim. Lead the 2510 fan wires through the upper right relief. Clamp the fascia and 10.5 mm frame with four M2.5 × 16 screws into the tapped yoke. Confirm the rotor spins freely and the fan cools the heatsink with carriage CPAP off.
5. Fit the ALPS controller to its front boss with the provisional M3 × 4 low cap. Connect its two plugs after the board is held. Remove the board for USB access if the actual receptacle faces the cowl. Verify the plug direction, actual board dimensions and button clearances before drilling.
6. Fit the four outgoing bundles and PTFE separately. Cycle a cold tool through the whole pickup and stow path. Verify latch retention and repeatable probe trigger with the same tether routing used during printing.

## Wiring assumptions

[Mellow's ALPS wiring guide](https://mellow.klipper.cn/en/docs/ProductDoc/ExtensionBoard/fly-alps/wiring/) shows a four-wire sensor connection to the inline controller and a second four-wire lead to the printer. Each cassette carries its own heater pair, PT1000 pair, fan lead, and controller output. The local sensor loop ends at the board. The red and gold leads show candidate exits from the block. Inspect the delivered heater, PT1000 bore and lead positions. The indicated wire diameters and bends are packaging envelopes. Several bend radii near the plugs are below 2 mm. Leave space for the real terminal bodies and compliant service loops before fixing these paths.

The approximately 35 × 14 mm PCB outline and screw location were estimated from [Mellow's controller photograph](https://mellow.klipper.cn/img/ProductDoc/ExtensionBoard/fly-alps/led.webp) using the visible [ADS131M02 TSSOP package](https://www.ti.com/product/ADS131M02) as a scale. The connectors, fan frame, board components and sockets are representative. The HC4 repository specifies a 1.5 m mainboard lead while the generic guide mentions 2 m. Measure the supplied length.

## Validation boundary

This is a packaging and assembly study. Threaded fasteners use simplified shanks. The screw-access table checks straight driver approaches on the bench, with the part off the machine. The access test excludes the supplier internals, flying leads, loose connectors and tools fitted later. It does not check wrench handles, torque, fastener grades, machining tolerance, thermal expansion or crash loads. No hardware has been built or heated. Before powered testing, verify each heater, temperature channel, heatsink fan and independent thermal protection with the actual electronics. Recheck ALPS zero and trigger after harnessing, during hot soak and after repeated changes.

The exported full STEP reopened with 121 valid solids. The smaller STEP reopened with 12. Across 16 driver approaches, the smallest sampled clearance to surrounding components was 1.27 mm at the rear screw pockets. A mesh-volume check screened the modeled parts against each other, excluding pairs internal to the original Mellow assembly. Only the three matching spherical seats exceeded 0.001 mm³. Rechecking the exact ball and pocket solids gave zero common volume for all three. The fan lead exits at the fan face and clears the relief in the yoke by 0.247 mm in the solid model. These are nominal CAD results before tolerances and motion.
