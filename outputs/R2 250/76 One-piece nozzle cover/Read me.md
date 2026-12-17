# DownDraft 76 · One-piece nozzle camera cover

[CPAP](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/f37a909269a966ee36039a0c) · [Dual 4010](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/524e5aa3394b12a08b73cfb0) · [Shared faceplate](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/a6ce45e180cefb74da51159c) · [Camera](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/fad4c5428b76546460f87e1a) · [65 wiring](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/5baf74732c60b3c338fd693b)

**Print one red cover.** The lens seat, two latch arms and wire slot are all part of that solid. The camera is a separate purchased item. Reuse the original cover screws and upper inserts. The optional fit sample is a cutaway test piece for the bench. It stays off the printer.

Open **Inspect 76.html** locally in a current WebGL browser. Use **Insert camera** for the board path and **USB run** to follow the lead. The slider shows rigid insertion, with no simulation of latch bending.

![Installed concept](Installed.jpg)

## Why C

All three designs were built and checked digitally. A has the cleanest closed shell but needs a bond and threading the cable. B allows top loading, with less resistance to sliding. C keeps two integral flexible arms, supports a prewired lead and removes the separate clamp, nuts and keeper. The final C model has revised arm relief and an open 2.45 mm lead slot. The Study folder contains the two alternative cover models.

## First fit

1. Start with **H2S - Sample.3mf**. Its Bambu Studio test slice estimated 1.21 g ASA and 36 minutes including startup. Confirm machine and filament settings, remove support carefully and check both arms move independently. Reject a sample with fused gaps or cracked arm roots.
2. Measure the [5 mm EZON EZ-EN50S-RT](https://www.aliexpress.com/item/1005010502363575.html), forward-facing OV9734 with its own six LEDs. The listing gives an approximate envelope. The retention shoulder, neck and board profile are reconstructed. The example collar is 5.32 mm across, neck 4.44 mm and nominal latch opening 4.68 mm. The lens ring is 5.44 mm in the model. The 5.94 mm seat and 5.12 × 4.12 mm board channel should accept the sample without forcing the PCB. A smooth sleeved probe without the neck needs a different latch.
3. With the cover removed, lay the lead through the open top slot and align the PCB flat with the tail channel. Insert the module tail first from the nozzle side. Gently spread both arms if needed and check that they spring back into the neck. Pull gently on the housing to check retention. Release both arms to remove the module. Do not pull the wires or press the glass. Check for play, cracks and heat creep. If the collar differs or the fit is loose, revise the CAD before use.
4. Check image orientation and focus with a target about 19 mm away. The optical axis is 35.5° down and centred left to right. It intersects a plate 0.2 mm below the tip at a point 1 mm towards the front. The camera sees the emerging bead beside the nozzle. The nozzle conceals its exact contact patch.
5. Print **H2S - Faceplate.3mf** or slice **76 Red cover.stl**. The H2S 0.4 mm, 0.12 mm layer ASA project test-sliced at 12.09 g and 1 h 28 min. Fit the camera and route the lead before installing the original screws. Check the ducts, heater sock and fan inlet. Confirm camera temperature against the supplier's 70°C ceiling during a heat soak.

## NC76 wiring

![Camera lead](Cable.jpg)

In Main, filter for **NC76** under **65 Voron R2 wiring**. The R2 Wire data table shows EZON76/LEAD to USB76/HOST, 637.452 mm at the centred pose. The 1.60 mm diameter is a cable envelope. The lead leaves the right-hand channel, passes up the toolhead beside the SHT36 and follows a separate loop to an external USB handoff above the rear rail. The SHT36's four-wire CAN and power loom stays unchanged. The endpoint is a handoff for the mini PC, without a modeled PC, converter or USB plug.

The board requires regulated 3.3 V. Keep USB 5 V off its 3.3 V pad. Verify the actual pad order and separate LED supply with the supplier. Use a flexible USB data pair and appropriate power wiring. The breakout colours are illustrative. Allow extra length for the real host location, terminations, anchor points and travel. The route includes a tight 2.65 mm nominal radius at the camera exit, so use flexible individual leads there and verify the jacket bend limit. Provide strain relief near the head and rear rail, keeping the tube free to slide. Restraints for NC76 are not modeled. Check the whole motion range cold before printing, including the cutter approach, rear extremes and bed tilt. The centre-pose CAD length is not a cut length.

## Checks and files

Onshape reported no interference in the two head checks. The new socket passed the static CAD screen with about 1.2 mm to the fan and a 0.92 mm vertical margin to the project's 20.15° static cone. The centred cable is close to the channel wall, about 0.16 mm at its tightest point. The rigid insertion check used 0.1 mm steps with the latch arms relieved and found about 0.12 mm minimum clearance seated with the arms at rest. No physical test of the snap, vibration life, temperature, full travel, signal integrity or focus has been performed.

The cover STEP and STL each contain one solid body. The 32 STEP is the five-part studio import including retained hardware. The 76 camera STEP holds the electronics and short breakout. The two full CSV files are snapshots of the Onshape electrical tables, with one wire and 29 guide points appended. Merge only NC76 into any future revisions. The previous 74 clamp feature is suppressed.

Run Source/build.py with the supplied dependencies to regenerate the cover and camera. Add --trials for the development shapes. The printed part was verified against the regenerated mesh. Review the print projects and routing separately after geometry changes.
