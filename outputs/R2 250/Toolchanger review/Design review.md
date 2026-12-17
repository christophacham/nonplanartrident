# Trident R2 250 · Nonplanar toolchanger

**Concept review · 15 December 2026** · [Current 00 assembly in Main](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/e1fc7d536dc0dd2fdafa8b66)

Start with two live tools on a five-position front bar. Use the H2S/H2D hotend on hand for the first fit. Test the lower-cost TZ-V6 v2 for the second bay and for steeper work. For this machine the slide has a useful advantage. It offers a transfer point close to the front edge of the bed and avoids lifting five sets of cables above the frame. The lift is worth pursuing if door clearance or the view of the bed matters more than height.

These are local layout models. The proposed Onshape workspace and assembly name is **01 Tridnet R2 Nonplanar Toolchanger**. No CAD changes have been made in Main. Dimensions are millimetres. The review meshes use metres in glTF coordinates. The diagrams show shortened service runs. They omit some fasteners, belt hardware and the full flexible loops. The internally overlapping envelopes for the drive, plug, fits and latch are for packaging only. No part is ready to manufacture.

## What changes with each tool

![Shared head with the H2 insert and lead route](01%20-%20H2%20cartridge.png)

- **Travels with the cartridge** · The complete hotend, including heater, sensor, heat shield, latch and sock, stays wired. A small dedicated heatsink fan can run while parked. One PTFE line and one cable bundle stay attached to each tool. A pair of filament drive gears grips the loaded strand inside the cartridge, so there is no need to thread it into a closed extruder on pickup.
- **Stays with the carriage** · One motor, a proposed spring-loaded drive coupling, the latch actuator and sensing, the CPAP fork and a single hose. The existing V9 outlets stay at the same height relative to the tip. A new bridge takes air from the rear to leave the front open. The original Nebula, cutter and full-width cover are omitted. Retain a small carriage harness for the motor and sensors. No heater current passes through the mechanical dock.
- **Stays on the bar** · Each station has a receiver for two studs, an open front for fan airflow, tool-presence sensing and a replaceable pad under the parked nozzle. The pad is at nominal contact height. Its spring compliance, heat rating, wiping action and service access need testing.
- **Locating and locking** · Three cartridge balls meet three pairs of rollers. A positive latch supplies preload. The drive coupling should float axially and engage after seating so its alignment errors do not set nozzle position. The drawings reserve space for these parts. The drive reduction, key engagement, latch force, sensor targets and power-off retention still need engineering.

### Bambu wiring

[Inspect the proposed lead route](H2%20wiring%20path.glb) · [Inspect the cartridge and carriage](Cartridge%20and%20shared%20head.glb)

Use the existing R2 Bambu model as the H2 reference. The body is 49.19 mm high. [Bambu lists a 49.2 mm insert](https://eu.store.bambulab.com/products/bambu-hotend-h2-p2s). The three rear fastener axes and Ø5.10 pilot recess follow the local R2 geometry. Keep the [H2S heating assembly](https://eu.store.bambulab.com/products/hotend-heating-assembly-h2s) with its insulation and connector on the tool. The [H2S service guide](https://wiki.bambulab.com/en/h2s/maintenance/replace-hotend-heating-assembly) shows the cable turning behind the assembly. The [H2D right heater](https://eu.store.bambulab.com/products/hotend-heating-assembly-h2d) also has a three-screw interface. The H2D left heater has a different mount. Check the actual exit and shield on the heater being used before freezing the bracket.

The mockup guides the low heater and sensor leads around the rear, up a recessed side channel, through a strain relief at the cold end and into an overhead loom next to the PTFE. The plug and insulation thickness are placeholders. Colours identify functions only. The photos do not establish connector pinout, temperature curve, voltage, driver suitability or bending limits. Retain independent thermal monitoring and heatsink cooling on each tool, including during handoff. Before enabling preheat, verify the heater and sensor, cable strain relief, cooling feedback, individual fault shutdown and available power. Start the control design with one active and one next tool allowed to heat, conditional on the verified power budget and valid tool states.

## Rack choice

![Front lift and front slide](02%20-%20Lift%20and%20slide.png)

| Proposed dimension or constraint | A · Lift | B · Slide |
|---|---|---|
| Motion | Two vertical guides, common shaft, supported park and lower stops | Synchronized side slides, rigid deployed stops |
| Nominal travel | 198 up | 64 forward |
| Deployed tip Y in R2 CAD | 64 | 32 |
| Parked tip Y | 64 | −32 |
| Additional hard envelope | About 144 above upper frame | About 133 in front of frame |
| Transfer line inside nominal front print edge | 33.2 | 1.2 |
| Main tradeoff | More overhead space, retention and moving mass | Door or enclosure extension, exposed tray and slide stiffness |
| Motion | [Lift cycle](A%20-%20Lift%20cycle.mp4) | [Slide cycle](B%20-%20Slide%20cycle.mp4) |
| Geometry | [Parked](Lift%20-%20parked.glb) · [Transfer](Lift%20-%20transfer.glb) | [Parked](Tray%20-%20parked.glb) · [Transfer](Tray%20-%20transfer.glb) · [Two tools](B%20-%20first%20two%20tools.glb) |

The five centres are X −315, −255, −195, −135 and −75 in R2 CAD. This leaves 5 mm to the nominal end of each X travel limit. The carriage spans 78.96 mm at the widest duct pair. At 60 mm pitch and a half-width of 16.25 mm for an adjacent cartridge, the lateral envelope leaves about 4.27 mm before tolerances and cable motion. The original front-left Crossbow station and its cable would be omitted in the 01 variant. The X beam and the rear hose path obstruct a direct rear approach to this front-loading carriage.

The mockups place the nozzle at Z −215.45, 10 mm below the current tip, with the ducts shifted with it. The level T-frame reference at Z −278.4 plus the existing +65 mm stroke reaches Z −213.4. Keeping the old tip at −205.45 would leave about 7.95 mm of air even at that limit. The new position puts zero nominal gap at +62.95 mm lift. Recheck machine datums and physical travel. This change also lowers the nozzle relative to the gantry and changes homing and usable Z.

**Transfer sequence** · Move the head back and establish that the entire rack corridor is clear of the tilted bed and print. Present and confirm the bar. Return the old cartridge to its own slot, confirm support, release the head latch and withdraw straight back. Cross to the new slot only once clear. Seat, latch and check the selected tool and drive engagement before withdrawal. Park and verify the rack, then apply the measured XYZ offset and prime. The movies show gross motion with shortened tubes and illustrative timing. They do not simulate flexible loops, latches, heating or firmware.

## Hotend order and clearance

![Priority order and mount heights](03%20-%20Cartridge%20shortlist.png)

[Seven cartridge mockups](Seven%20cartridge%20concepts.glb) · [All eleven qualifying hotends](Clearance%20by%20hotend.csv) · [1,991 core withdrawal samples](Core%20extraction%20samples.csv) · [INDX geometry check](INDX%201.19%20angle%20check.csv)

1. **H2S / H2D** · Use the existing part to test wiring, parked cooling, handoff and everyday printing. The silicone sock is the first obstacle by the project's clearance rule.
2. **TZ-V6 v2** · Best new purchase for a low-cost pair if the actual nozzle matches. The V6 model has more angular clearance than the H2. The supplied TZ nozzle profile and sustained ABS throughput still need measurement.
3. **HeatCore Air** · First flow alternative. The earlier comparison estimates 40–45 mm³/s in ABS. The local geometry uses an ALPS body with probe parts omitted. Confirm the plain Air version.
4. **Dragon ACE + MZE** · The 59.40 mm stack needs a different seat and a higher fan.
5. **Rapido HF** · Check the actual lead route. The source model includes open surfaces.
6. **Rapido X** · Verify the 62.7 mm stack against real hardware because of the original CAD validity warning.
7. **Goliath Air** · The mockup raises the fan centre to 60.5 mm, clearing the nominal heater lead conflict. Fan coverage, strain relief and mounting remain open.

### What the checks mean

The local DD20 meshes were aligned by nozzle tip. For each of the eleven cores, the test moved the hotend 0–45 mm toward the front in 0.25 mm steps against both original V9 side meshes. The seven new cartridge envelopes were also screened against the ducts over 0–50 mm at the same spacing. The smaller of these two sampled distances is reported for each shortlisted tool. Minimum values are nominal triangle-to-triangle distances. A minimum between samples can be up to 0.125 mm lower from spacing alone. Actual hardware and print variation add uncertainty.

The project compares each mesh vertex at height z and radial distance r with the slope starting 0.75 mm from the tip axis. Its limit is the smallest atan2(z, r − 0.75) outside that rim. A second diagnostic takes an unbroken plane 0.20 mm below the nozzle centre and includes the nozzle flat. That limit uses atan2(z + 0.20, r). These answer different questions. H2 is **20.15°** by the rim and **15.84°** in the second case. The TZ reference is **24.85°** and **24.60°**. At 20° the H2 reference would need about 0.258 mm vertical standoff from the ideal plane just to avoid contact. This is a geometric comparison, not a layer-height prescription. A real nonplanar path also depends on bead shape, part geometry, direction, tilt kinematics, calibration and tolerances.

The [parked-rack XY check](Parked%20bar%20XY%20screen.csv) sampled an 11 × 11 grid over 250 × 250 mm for each option. The rigid H2 carriage and a bounding box for its core cleared the sampled static frame, guides and parked tool envelopes in all 242 poses. This excludes the moving beam, belt paths, bed and part, cable loops, CPAP hose, fastener tolerances and dynamic deflections.

The frame checks use the local R2 mesh with the old head and cutter omitted. The sampled rack motion checked the bar, station hardware and cartridge shells against a static chassis reference. The old T-frame fit study already found some upper-limit conflicts at 20° of tilt. No angle here certifies machine travel. The new rear air bridge is a routing envelope. Prior CFD does not apply. There has been no physical, thermal, endurance, drive-force or repeatability test.

## What to buy first

If a complete H2 assembly is available, use it. A spare bare nozzle alone still needs its dedicated wired heater and clamp. As a cost check on 15 December 2026, Elefun listed the [H2 insert](https://www.elefun.no/vare-71192/3d-print-bambu-lab-deler-hotend-h2-p2-x2-series-04-hardened) at 299 kr, the [H2S heater](https://www.elefun.no/vare-73732/3d-print-bambu-lab-deler-hotend-heating-assembly-h2s) at 499 kr and a [sock pack](https://www.elefun.no/vare-71057/3d-print-bambu-lab-deler-silicone-sock-for-hotend-h2-p2) at 69 kr. That makes 867 kr at first checkout or 568 kr with an insert on hand.

The [HTA3D TZ-V6 2.0 kit](https://www.hta3d.com/en/tz-v6-2-0-hotend-for-1-75mm-filament) was €22.99 including Spanish VAT, with nozzle, heater, sensor, leads and sock. Compare delivered prices in Norway before ordering. The [Mellow HC4 UHF Lite](https://3dmellow.com/products/heatcore-4-uhf-alps-hotend) is worth testing if measured flow justifies the higher price. The estimates omit the carriage, electronics, mounts, gears, cooling, freight and destination charges. The screenshot's ABS rates are comparison inputs, not controlled side-by-side measurements.

## Design precedents

- [Bambu Swaptek](https://blog.bambulab.com/swaptek-system-how-does-it-work/) and [P3C engineering overview](https://blog.bambulab.com/bambu-lab-p3c-brings-home-its-h3c-technology-at-half-the-price/) informed dedicated loaded tools, advance heating and rack retraction. Here the driven gears stay on each cartridge to avoid building an actively opening filament clamp into the head.
- [Bondtech INDX simplified STEP 1.19](https://github.com/BondtechAB/INDX/blob/main/CAD/INDX_simplified_1.19.step) and [dock guidelines](https://github.com/BondtechAB/INDX#dock-design) informed the three-point seat and pitch comparison. The STEP's CPAP lip is about 3.20 mm above the closed tip at radius 20.51 mm, or 9.20° under the same rim rule. The R2 keeps its own outlets and a wired heater on each tool.
- [CxChanger](https://github.com/cx330-TXY/CxChanger/blob/main/EN-translation/README-EN.md) demonstrates preheated wired tools and parked ooze control. [E3NG](https://github.com/emna2881/E3NG-Toolchanger/blob/main/Docs/build_guide.md#6-hotend-tool) uses a TZ-V6 3.0 cartridge with dedicated fan and PTFE. Its mount does not verify the 2.0 part. [TapChanger liftbar](https://github.com/viesturz/tapchanger/blob/main/Dock/Liftbar/Liftbar.md) provides a fixed-gantry lift reference. [Chimera and Spark](https://github.com/vvchik/awesome-toolchangers) explore gear sets on removable tools.
