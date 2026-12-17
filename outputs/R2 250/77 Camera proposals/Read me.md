# DownDraft · Three retention proposals

Open **Compare in 3D.html** in a current browser. Pick A, B or C, then **Installed** to swap toolheads. Drag the model to rotate, choose **Explode** to separate parts or select **C section** for the load path. The explode slider is a parts diagram. It does not simulate assembly or flex. The section represents the barrel as a solid at its collar diameter.

## Recommendation

Prototype C first for rapid direction changes. The two screws pull a flat metal strip against two printed shoulders. A compliant pad is intended to keep the camera barrel seated against both faces of a V. Raised steps on the printed cover limit axial travel. The shoulders control how far the strip can close. Grip still depends on the real camera, pad compression, print accuracy and service temperature. A small amount of lead slack and independent strain relief on the fixed part of the moving toolhead are essential. The cable should never retain the module.

Choose B if access to the retaining screw matters more. The fork stops the collar passing out through the front. There is no pad to take up play. Choose A if simplicity and standard hardware matter most. The split sleeve relies on friction. Its ability to close without loading the LED board needs a bench check.

![All three proposals](Compare%20mounts.jpg)

| Proposal | Added hardware beyond the existing cover screws | Fitting and access |
|---|---|---|
| A · Pinch collar | M2 × 10 socket screw and M2 hex nut | Feed the lead first, seat the barrel, close the split with the screw. Both duct sets obstruct straight driver access once installed. |
| B · Locking fork | One custom 0.8 mm flat metal fork, M2 × 5 socket screw and brass insert | Seat the module, slide the fork around the neck, secure it with the screw. The screw is accessible on both heads. The CPAP duct restricts fork withdrawal at about 11.75 mm. The sock interrupts straight module withdrawal at about 9.7 mm on both heads. Remove the cover to swap the camera. |
| C · Padded bridge | Two M2 × 5 socket screws, two brass inserts, flat metal bridge and compliant pad | Fit the inserts, lay the prewired camera into the open saddle, locate the pad over the structural barrel, then fit the bridge with the cover off. Remove the cover to reach the screws. |

![Section through the bridge and inserts](Bridge%20section.jpg)

## What the mockups establish

Each uses **one printed cover**. The base STEP contains only the cover. The matching assembly STEP adds reference camera geometry, a short wire breakout and the proposed fasteners. Positions follow the existing printer coordinate system. The 3D viewer also shows the relevant portion of the head and NC76 lead. No live Onshape geometry or wiring was changed.

The camera is the [5 mm EZON OV9734 module](https://www.aliexpress.com/item/1005010502363575.html) with six built-in LEDs. The nominal lens position is 16 mm forward and 10.5 mm above the tip. The 35.5° aim points 1 mm ahead of the nozzle at a 0.2 mm gap. Dimensions of the barrel and electronics are estimates. In particular, the model assumes a 5.32 mm structural collar and 4.44 mm neck. Verify that the collar exists, carries clamp loads without shifting focus, and can be gripped independently of the LED board and glass.

Local CAD checks used the parked CPAP and dual-4010 head geometry, the same NC76 lead path and a straight 2.96 mm diameter driver envelope. All three holder assemblies cleared the checked adjacent components. The nearest non-mating component was the hotend fan at about 1.2 mm. The printed additions retained about 0.92 mm of margin relative to the prior 20.15° static nozzle clearance screen. This is not a qualified operating tilt. Cable space is tight at the exit, about 0.13 mm at the closest modeled point.

The fit study moved the rigid camera body in 0.125 mm increments through the open mount with its clamp hardware removed. The wires were checked separately at the seated pose. For C the V-seat approaches within roughly 0.02 mm of the nominal collar. This is a locating surface intended for contact. Do not rely on that separation as a printable tolerance. Recheck fit and orientation on a sample.

The C strip is drawn at 16.9 × 5.4 × 0.8 mm with 12.3 mm hole spacing. The pad is shown in its installed shape, with a nominal 0.45 mm centre gap to fill. Select its free thickness and hardness after measuring the camera and the printed seat. No torque or preload is specified. Before friction or pad preload is considered, nominal axial stop-to-stop travel is about 0.21 mm for B and 0.31 mm for C. A has no positive withdrawal stop. These geometric limits do not predict vibration amplitudes.

## Bench checks before adoption

1. Test the actual module at about 19 mm working distance. Verify the structural contact surfaces, packaging and lead exit before making the metal pieces.
2. With the cover off and the camera seated, check that a gentle tug on the restrained jacket does not shift the board. Check the six LEDs, glass and solder joints remain clear. Confirm the strip seats evenly without bowing.
3. Confirm full travel, tool access, fan clearance and wire slack cold. Compare a stationary target image before and after repeated travel reversals, returning to the same reference pose. Check for changes in framing, focus and any visible slip.
4. Repeat under representative heat after checking the module's temperature limits. Stop if the barrel turns, the image shifts, a fastener loosens or the pad loses grip. No parts have been printed, load-tested or thermally qualified in this comparison.
