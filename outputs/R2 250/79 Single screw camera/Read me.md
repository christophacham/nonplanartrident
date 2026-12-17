# DownDraft 79 · Single-screw camera prototype

**Recommendation.** Try the small fit sample first. The one-screw prototype saves one M3 screw and one heat-set. The printed arch now carries one end of the load. Keep the two-screw version 78 as the comparison until the new pocket and pad have passed a physical heat and motion test.

Open **Inspect 79.html** locally in a current browser. Choose **Fit the strap** and move the slider to the left to seat the plain end, lower the screw end and fit the screw. The slider illustrates rigid motion only. Choose **Section** to see how the red arch captures the strip. The two original upper fasteners stay unchanged.

![One-screw design](One%20screw.jpg)

## Parts for a full build

| Part | Quantity | Notes |
|---|---:|---|
| Red cover | 1 | Print 79 Cover.stl or H2S - Faceplate.3mf. It replaces cover 78. |
| Camera screw | 1 | M3 × 6 button head |
| Camera insert | 1 | Standard Voron M3, 5 mm outside diameter, 4 mm length. Printed pilot Ø4.6 mm. |
| Flat stainless strap | 1 | 18.50 × 6.00 × 1.00 mm, one Ø3.36 mm through hole, centre 3.20 mm from the short end and 3.00 mm from either long edge. Four R0.65 corners. Deburr the edges and keep flat. |
| Insulating compliant pad | 1 | Approximately 3.18 × 2.18 mm footprint, centred over the structural collar. Select thickness by measurement. |
| Existing upper attachment | 2 sets | M3 × 6 button heads and M3 × 5 × 4 heat-sets. A new full cover needs **three** inserts total. |
| Existing hardware | Reuse | Original four front screws, 2510 fan at the version 78 position and the 5 mm EZON with its integrated LED ring and NC76 lead. |

Use the one-hole DXF. The previous two-hole bridge is longer and wider. The new receiver occupies the old insert position. Leaving a screw out of version 78 does not provide the same support.

## Installation

1. Work with a cold, removed cover. Install the camera insert flush before fitting electronics. Remove support and stringing from the through-pocket. Check the plain end slides freely. Its narrow end is nominally 1.20 mm high for a 1.00 mm strip. Do not force or pry open the arch.
2. Place the camera in the stepped V-seat. Lay NC76 into its original channel, with independent strain relief on the head. Confirm the lens ring and solder joints are clear. The prewired camera is still a dimensional reference.
3. Locate the pad on the underside of the strip, about 10 mm from the drilled end, offset towards the lens. Check it contacts the barrel only. Keep it clear of the LED board and electronics. Measure the gap under the actual installed strip. The model shows a 0.45 mm central gap at the flat position. Slot clearance can let the strap lift slightly under load. The 0.65 mm pad in the insertion study is a trial envelope, not a prescribed free thickness.
4. With the screw end raised slightly, slide the plain end through the printed arch. Lower the drilled end onto its seat and check the hole aligns. The modeled path tips the strip about 6.4° and slides it 3.6 mm. The straight tool path is blocked by the hotend when the cover is fitted. Assemble off the printer.
5. Install the M3 × 6 screw with a 2 mm hex driver. Seat it without bending the strip. If the camera can twist, the strap lifts or the pad rolls, correct the fit before applying power. More screw torque cannot remove excess play in the pocket.

## Test and decision

The optional 2.48 g **79 Fit sample.stl** is for the bench only. The H2S 0.4 mm nozzle ASA projects test-sliced at 47 min 43 s for this sample and 1 h 27 min 51 s for the 13.80 g full cover, including startup. Confirm supports and material settings on your own machine.

The nominal models cleared the parked CPAP and dual-4010 geometry. A rigid insertion sweep found no collision during the tilted slide, with only about 0.045 mm clearance on the chosen path. This is not a print tolerance. Check the slot, heat-set seating, alignment and pad compression on real parts. The camera still aims 35.5° down and 1 mm ahead of the tip at a 0.2 mm layer gap.

With the actual camera fitted, check play cold and after a representative heat soak. Confirm that the wire cannot tug on the board and that the image returns to the same position after gradually increasing travel reversals. Watch for a lifting tongue, whitening or cracking at the arch roots, rattling, frame drift or loose hardware. No physical or dynamic retention test has been performed. The two-screw design provides more symmetric support and is the fallback if the slot creeps or wears.

The STEP assembly uses installed insert clearances. Use the printable STEP or STL for fabrication. Source/build.py regenerates the printed parts and the strap locally. Version 79 is a separate prototype. Version 78 remains in Onshape.
