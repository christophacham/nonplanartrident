# Trident R2 250 · Onshape wiring 65

[Main printer](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/e1fc7d536dc0dd2fdafa8b66) · [65 Voron R2 wiring](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/5baf74732c60b3c338fd693b) · [Trace wires offline](Trace%20wiring.html) · [Whole printer schedule](Whole%20printer%20schedule.csv)

**Routing and cold-fit review.** The 86 Onshape entries use 57 logical connector references and 172 endpoints. Some are cable assemblies or handoffs. The pin names describe intended functions. Confirm actual connector cavities, polarity, wire sizes and current capacity before assembly. The model does not certify electrical safety or the motion envelope.

## Finding a wire

In Main choose **01 - Wiring on**, **02 - Wiring off** or **03 - Wiring and all four USB fit models** under Display states. Expand **65 Voron R2 wiring** and search for the wire ID. In 65, open **Custom tables → R2 Wire data**. The References and Routes tables give the pin map and connector-to-connector lengths. The [offline viewer](Trace%20wiring.html) uses simplified hardware from the parked printer. The original Onshape assembly governs fit.

## Editing the connections

| Onshape tab | Purpose |
|---|---|
| [65 Voron R2 wiring](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/5baf74732c60b3c338fd693b) | Route data, wire references, retained straps, named clip channels, eight circuit groups, connector envelopes, mockups and the assembly display feature. |
| [66 Harness connections](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/7e8e1d991fa9b25ff8dbe4a5) | Local features that call the published Cable/Wire Routing suite. The references use explicit pin positions at existing connector faces or modeled handoffs. |
| [67 R2 from-to](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/3d56931dc0dc184e296b8257) | [Electrical list](67%20R2%20from-to.csv). One row per routed wire or preterminated assembly. The diameter is a modeled outside diameter in millimeters. Color is a CAD identifier. |
| [68 R2 channels](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/991b8056d929a5a548ac86d5) | [Geometry](68%20R2%20channels.csv). Ordered control points in installed millimeters, local bend radii, retained tie locations, plugs and provisional hardware bounds. |

Use **Update** on the existing CSV tab to keep the references linked. Match the Wire ID in 67 to the ID in 68. Each route starts at index 0. The first and last XYZ positions in 68 locate the reference pins. If a connector moves or a wire changes pin, update the endpoint geometry too. The positions are fixed in printer coordinates. Shape edits alone do not follow a moved component. For an interior adjustment, edit **R2 Wire clips** in 65, add a waypoint change, and set the wire ID, index and offsets. For Mock and Plug rows in 68 the last three fields are the opposite XYZ corner.

The [published suite](https://www.onshape.com/en/resource-center/tech-tips/tech-tip-how-to-use-custom-features-for-wiring-in-onshape) supplies Route Data, Wire Reference, Wire Clip, Wire Route and the tables. The project uses named channels along the retained deck runs, with one guide per route. The matching tie IDs are listed in [Restraints](Restraints.csv). Studio 61 supplies the original physical tie bodies. Leave **R2 assembly wire solids** enabled so the rigid Main instance can display the routed solids while 65 retains the route composites. Studios 60–62 are suppressed in Main.

## Installed equipment and assumptions

- **Cutter.** Main uses passive 39E. The 39B dowel dock is suppressed. The earlier MG90S mechanism, servo lead and J3 adapter are inactive. They remain available in the earlier reference studios.
- **Part cooling.** Each 24 V two-wire 12032 has its own proposed output, left on FAN1 and right on FAN2. The supplied GDB4010 label identifies a different 40 mm model. Confirm running and startup current and switched-power compatibility for both 12032s. [BIQU's Octopus V1.1 FAQ](https://support.biqu3d.com/hc/en-us/articles/6386852058777-Octopus-V1-1-Mainboard-FAQs) recommends a maximum of 2 A per port.
- **Eco Turbo.** EC1 and EC2 run from the onboard control input to FAN0. EV1 and EV2 reserve a separate 24 V feed from J1. There is no J2 enclosure. The negative control contact is a switched signal. Keep it separate from the supply return. Check the [Eco Turbo interface guide](https://global.bttwiki.com/Eco%20Turbo%20Kit.html).
- **Electronics cooling.** The four bay fans stay on the manual controller. The amber J4 envelope uses the deck's 41 × 34 mm seat pattern. Left exhaust and right intake remain unchanged.
- **Motion and CAN.** M0 is drive B, M1 drive A, M2 front left, M3 rear, M4 front right. MOTOR2A denotes MOTOR2_1. A1, A2, B1 and B2 are phase labels. Confirm actual coils and mating order. Sensorless XY is retained. The four K leads meet the fixed end of the SHT36 umbilical in 42. The Pi uses one USB link to the Octopus [CAN bridge](https://www.klipper3d.org/CANBUS.html#usb-to-can-bus-bridge-mode). Confirm CAN polarity, termination, strain relief and twist.
- **Pi and display.** Separate 5 V branches from the front supply serve the Pi 5 header and the display. P2 and P6 are provisional physical header locations. Verify the actual contact arrangement, return and combined 5 V load. J8 represents the output adapter at the RS25 face. The model does not establish that one header contact can carry the load.
- **Bed and input.** The heater uses the SSR controlled by HE1. The sensor uses TB. Confirm the relay markings, real distribution hardware, protective earth, covered terminals, conductor selection, fusing, strain relief and thermal protection with a qualified person before energizing. The AC review starts with the [Voron Octopus guide](https://docs.vorondesign.com/build/electrical/v1_octopus_wiring.html). Green PE geometry identifies the protective-earth circuit. Wire identification must be checked independently of the CAD colors.

## Checks and remaining gaps

The 86 cable IDs in the Main instance matched the 86 Onshape rows. [Wire lengths](Wire%20lengths.csv) records the live connector-to-connector distances. The sum is 28.239 m across the new routes. It includes parallel conductors and cable envelopes and excludes assembly-owned continuations, service allowance and termination allowance. Do not use it as a cut list. The suite's minimum bend setting is unassigned pending jacket specifications. The [route checks](Route%20checks.csv) list geometric minimum radii for the guides, not allowable manufacturer limits.

The exported route meshes were matched to the guide paths. The wire-to-tie mesh screen found no intersection with the 56 retained straps. This check cannot establish tightening access, physical retention or collision-free motion. The [support review](Support%20review.csv) flags long intervals along a wire. The 125 mm threshold is for inspection only. The main issues are the two blower returns, the Eco power pair with no intermediate strap, the right rear CAN return and the USB rise near the 5 V enclosure. No new mounting points were added.

[Retained segments](Retained%20segments.csv) records 17 existing path sections in 20, 42 and 52. The moving bed and toolhead loops remain in their original models, with the Pi front rest in 52. Their lengths are separate because a single jacket can carry several circuits. The [pin register](Pin%20register.csv) lists both endpoints of each new run. The [mockup register](Mockup%20register.csv) lists unverified hardware and locations. Amber parts have no verified production mounts.
