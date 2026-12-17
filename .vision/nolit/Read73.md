# Rear camera 73 · Trident R2 250

[Main assembly](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/e1fc7d536dc0dd2fdafa8b66) · [73 Rear camera - bed level](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/8fe73bac96e0fdcd0e2a8d41)

The compact rear camera mounts beside the air hose with the black rear panel in place. The **70 Cameras** folder in Main contains the two frame camera modules. Station 73 is grouped with the frame-mounted 72 kit, which carries C, E and F. Use the DownDraft selector in Main to switch between CPAP and Dual 4010.

![Prototype and views](Rear%20camera%20views.jpg)

## What to fit

Use a short square camera, 15 × 15 × 22 mm including the lens, with a flexible captive lead. The model represents a size target. Verify the purchased unit against the seat and cable path. A large plug on the back or a longer lens needs a new check. The 86.5 mm IMX415 hit the rear panel and drive motor when placed on the proposed optical axis. Angling it farther into the opening put it into the CPAP hose in the tested alternatives.

At 77° horizontal field the working centre distance is approximately 215 mm. A ruler at 215 mm perpendicular to the optical axis should span about 342 mm across the full image. Start with manual focus there. Check actual horizontal width, near focus and the USB strain relief in the final capture mode. A measured 85–90° horizontal field improves the corner coverage if available. Nominal focal length and advertised diagonal field alone do not determine this.

## Mounting and bench check

1. Print one **73-01 Drop bracket** and one **73-02 Fork**. The H2S project uses a 0.4 mm nozzle, ASA, 0.16 mm layers, four walls and supports. A Bambu Studio test slice estimated 8.16 g and 1 h 15 min including startup. Remove support from the socket and fork channels. These are unprinted prototypes.
2. Check the housing in the 15.55 mm square seat, which has a 16 mm front opening. Insert the lens from the back of the holder. Slide the fork into the side channel around the cable. Check retention and secure the fork against lateral vibration before running the printer. The slot is 2 mm thick and the fork is 1.6 mm. Check for play, lead pinching and free focus-ring rotation.
3. With the printer stationary and powered down, attach to the underside of the rear horizontal 2020 using two M3 × 8 button screws and two suitable M3 slot nuts. Screw axes are **40 and 54 mm in from the right end of the 240 mm crossrail**, measured toward the centre of the printer. Verify the nuts engage the actual slot. Leave the existing drive bolts in place.
4. Route the lead down the back away from the hose and the moving bed. Orange in the local renders shows the fork and the proposed cable exit. The CAD includes a 3.6 mm diameter cable with a 15 mm centreline bend and the first short drop. Check the real strain relief and bend requirement. Anchor the rest of the lead independently. No full USB run to the host is modeled.
5. Confirm clearance through the rearward gantry travel and the intended bed motion before operation. Check the hose at full airflow and at operating temperature. No physical clearance, vibration, thermal or optical testing has been performed.

## Height and view

The front lens datum in printer coordinates is **X −107, Y 351, Z −200 mm**. The bracket turns the lens 24° toward bed centre from the forward direction, then pitches it down 1.6°. The saved level surface is at Z −213.4, giving 13.4 mm lens height above the sheet. The tip is at approximately Z −205.45. For the first-layer image only, the sheet was raised by 7.7 mm to Z −205.7. That puts the lens 5.7 mm above the surface. This optical example assumes a 0.25 mm tip gap. The actual lift limits and printer calibration have not been changed.

![Lens height comparison](Lens%20height.jpg)

## CPAP and motion checks

Onshape reported no static interference between the prototype and the printer in either head configuration with Hybrid V2 selected. The local mesh checks found 3.0 mm to the motor support, 5.46 mm to belt B, 7.40 mm to the modeled corrugated hose and 8.42 mm from the cable allowance to the panel. The bracket and frame nuts intentionally seat on the rear extrusion. The service-loop sweep sampled 2,601 XY positions. The minimum moving hose envelope clearance was 9.14 mm, with 8.51 mm to a guide envelope. The different numbers refer to the lower fixed hose run and the moving section above it. The modeled CPAP head and beam swept bounding boxes give conservative lower bounds of 30.0 and 9.6 mm respectively. These checks are specific to this model and the level-bed study. The camera mount is fixed to the frame, so the view changes with bed tilt and print height.

## What the fourth camera adds

At the assumed field, 73 alone saw the near-tip point from 2,470 of 2,581 sampled CPAP positions. Keeping the front pair and replacing the elevated rear-left camera C with 73 gives two or more views at 98.76% of CPAP samples. Keeping C too reaches 99.88%. Use E and 73 for the nozzle. F gives an overview, and C is useful when tall parts hide a wall. On the centred 80 × 80 × 160 mm block, mean sampled surface visibility rose from 88.12% with E, F and 73 to 96.08% with all four.

![Nozzle visibility](Nozzle%20map.jpg)

![Print comparison](Print%20comparison.jpg)

The dense nozzle sweep uses a 5 mm grid and excludes the 20 front-left CPAP cutter samples. It tests a single point about 0.25 mm below the tip with no object blocking the view. The separate plate and object studies use 48 sample poses, and the printed blocks use the top and four side surfaces. All are geometric estimates. The optical model uses local motion-study meshes with the rear panel, probe and hose geometry. Minor hardware and recently revised wiring may vary from the current assembly. Lens distortion, focus, glare and hose flex can change results.

The CSV files contain individual positions, field-of-view sensitivity and distances. The distances in Moving hoses.csv are capped at 30 mm. Build 73.py regenerates the camera prototype and print parts locally with the dependencies listed in the script.
