# Trident R2 front lift, dock and service study

These files isolate the moving rack, stationary guides and service paths so their interfaces can be reviewed separately. The cartridge, receiver and printer are in the parent assembly. All STEP files use printer coordinates in millimetres. Positive Y points rearward and positive Z points upward. The GLB views use metres with Y up.

## Choosing a view

| File stem | Position | Contents |
|---|---|---|
| Handoff - Lift and looms | All five tips at Y64, Z−215.45 | Frame, low rack, ten tool services |
| Working - Lift and looms | T2 at Y168, Z−215.45 | Frame, raised rack, ten tool services |
| Live - Tool lines and CPAP | T2 at Y153.251, Z−215.45 | Ten tool services plus the common hose, drive cable, fittings and clips |
| CPAP and drive loom | Same live position | The common services only |

The two raised positions have the same rack geometry. Use the set of services matching the active head. The lift height is 198 mm, so parked tips are at Z−17.45 when the rack is up. Dock centres T0 through T4 are at X−315, −255, −195, −135 and −75.

## Mechanics

The Y10 rear faces of both front uprights carry adapters. Two M5 screws per side enter the frame slots at Z−109.45 and −60.45. The masts step around the existing upper side members. A single upper shaft aligns the two 6 mm belts. The pulley centres are 232 mm apart. Twenty teeth on a 2 mm pitch give a nominal 504 mm belt loop before any tension adjustment. Guide blocks wrap the rails, and a bracket on each block grips the forward belt run. The stop defines handoff height. The two proximity pickups on each mast provide separate low and high position references.

Each station receives two steel studs at X±10 and Z97 relative to the tip. The 5.9 mm heads enter 6.5 mm wide pockets horizontally. Their undersides bear on the Z94.05 lands. Two flush magnets pull the heads forward and narrow lower lands limit rocking at the edges of the fan cover. A central volume reserves space for a presence detector. Withdrawal is straight toward +Y. The replaceable catch sits 2.01 mm below a parked tip. Flexible wipers at Y+9 and +11 overlap the tip plane by 0.25 mm. Disable contact probing during docking and wiping.

## Routing

The PTFE envelope is 4.1 mm OD with a 2.5 mm bore. The 4.9 mm loom follows at X+9, Y+1. Feed pairs start 107 mm above their tips. The sliding comb is at Z204.55 and routes extend another 10 mm. These curves end before the external take-up. Their lengths in Route measurements.csv are free draws, not cut lengths. The parked draw is 153.72 mm per line and the lowered draw is 351.72 mm. Allow for additional XY movement when sizing each external loop.

At the live position, the common hose follows the 15 mm bore from the manifold at (−195, 203.251, −90.45) to the Eco cuff at (−101.041, 355.365, −354.949). A curved outer sleeve grips both sides of the joint. The smooth 19 mm jacket models the outside of the existing corrugated hose. Its 697.55 mm centreline includes 496.372 mm to the rear guide plane. The 6 mm drive loom starts at (−184, 208.251, −123.45), enters the revised rear arm clip at X−165.5, Y364 and joins M04 at Z−483. Its centreline is 808.36 mm. These values exclude termination allowances. Three sliding clips maintain 15.6 mm spacing on the return loop.

## Scope of the checks

The checks use the local R2 frame mesh, the 41-piece receiver with F ducts on both sides, the 121-piece C2 cartridge, the hose sleeve and both retaining bands. The open state rotates the latch arms 11.6° outward about their vertical pivots. All receiver parts remain present. Distances are nominal, before print variation, runout or thermal growth.

| Check | Result |
|---|---|
| Rack motion | 199 positions at 1 mm intervals. The loaded rack clears the frame by 1.50 mm. The 0.20 mm guide gap excludes the intended belt and lower stop contacts. |
| Lift at Y153.251 | Conservative 43 × 54 × 111 mm boxes in all five positions clear the open receiver by 51.19 mm, the loaded receiver by 35.55 mm and the stationary service routing by 107.25 mm. |
| Tool transfer | 359 positions from the centre pickup to Y153.251. The nearest adjacent cartridge clears the loaded head by 4.16 mm. The receiver clears the dock and beam by 17.51 mm. The lower rocking stops clear the fascia by about 0.10 mm. |
| Wiping and release | Flexible fins contact the tip at +8.25–9.75 and +10.25–11.75 mm of withdrawal. The F ducts clear the cartridge by about 4.12 mm. The stud seats and receiver datums have nominal contact. Mesh tessellation leaves small apparent gaps at those interfaces. |
| Parked motion | 121 XY positions at 25 mm spacing give 1.43 mm minimum mesh clearance. Another 246 positions along both outside edges at 0.5 mm Y spacing locate the closest pair near X−320, Y51.8. |
| Exact side check | The F duct and lower idler retainer clear by 1.419 mm at the closest sampled position in the solid model. The lateral separation alone is at least 1.418 mm from the 166.05 mm retainer offset, 125 mm travel and 39.63143 mm duct extent. |
| Tool lines | Minimum receiver clearance is 3.56 mm in each of the three illustrated states. The common sleeve clears the tool lines by 31.26 mm during handoff and 36.55 mm in the live pose. The tool outlets and service endpoints have intentional contact. |

The full common supply uses the live pose only. The XY screen moves the head, cartridge and short sleeve. It does not model the flexing rear loop, a tilted print, cable sag or dynamic loads. Test the full XY path with real hose, wiring and external take-up before driving the stage. Verify air sealing, bend limits, actuator loads and braking, rail preload, belt tension, magnet pull, temperature limits and repeatability on hardware. Motor, brake, fastener details and sensors are design envelopes. This review set is unsuitable for fabrication without that work.
