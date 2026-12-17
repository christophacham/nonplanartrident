# Passive cutter dock · Trident R2 250

[Location and hardware](Front%20left%20cutter.png) · [Motion study](Passive%20cutter%20cycle.mp4) · [Printer at first contact](Trident%20-%20first%20contact.glb) · [Dock and shoe STEP](Passive%20cutter%20dock%20-%20first%20contact.step)

**Fit study only.** This concept keeps the integrated CPAP side intact and leaves the original Crossbow lever in place. No changes were made to Trident Main or printer firmware.

## Fit

The charcoal bracket sits on the inside face of the left front upright above the idler. A pair of M5 button-head screws on 20 mm centers represents a T-slot mounting. Match the screw lengths to the actual T-nuts. Slide the bracket along the upright to align the center of the 1.5 mm wear pad with the lever. The two orange halves wrap the lever tip and use two M2.5 fasteners. Their rounded outer end travels across the pad during the press. Colors identify the parts in the model.

The STEP contains ten solids for the new parts and fastener references. The stop is in printer coordinates. The shoe is at first contact, with the nozzle at CAD X −318 mm, Y 39 mm. To position the shoe group on the original centered assembly, translate the two halves, screws and nuts by (+122.996, +114.251, 0) mm. Leave the bracket and pad stationary. The GLB shows the layout with a level bed, a representative hose shape and simplified hardware. Belts and some internal parts are omitted.

## Motion

The modeled head slides left in front of the pad, moves toward the rear to make contact and continues rearward so the lever rotates toward the front. It retraces Y until the lever is free, then exits right. Keep a provisional 10 × 31 mm rectangle at the front-left of the nominal bed clear during normal prints, travel, homing and parking. Routes through that rectangle need explicit review. A slicer exclusion alone does not constrain every travel move.

The geometric study assumes a **19°** stroke. It requires about **13.36 mm** of Y motion after contact. These are trial values only. The mechanism has no separate hard stop in the model. Measure the real stroke and return before defining a machine move.

## What the CAD showed

| Interface | Minimum modeled clearance |
|---|---:|
| Stock lever to CPAP side, at rest | 0.42 mm |
| Added shoe and fasteners to left duct, sampled every 0.25° | 1.17 mm |
| Fixed mount to original lever on the approach and press | 2.49 mm |
| Bracket to front idler housing | 4.20 mm |
| Shoe to front idler housing on the approach and press | 4.25 mm |
| Resting shoe to dock outside the proposed corner, bounding boxes | 2.80 mm or more |

The pad is the intended contact. The nominal solids met at each whole degree from 0 to 19 without overlap. A shorter shoe placed the lever too close to the stop, so this version moves the contact farther outboard.

The internal cutter linkage is approximate. The imported blade-holder screw and lever overlap slightly even at rest. A simple sliding model also shows a small overlap during rotation. Actual pivot play, retention, clamp slip, cutting force, return and separation of filament need a bench test. Check the slot with the lever released and the actual screws installed. Check the full approach by hand with power off and the bed supported before attempting powered travel. No machine commands are included.
