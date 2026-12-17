# Trident R2 250 · Lighting for camera inspection

This is an offline layout proposal for the open front and sides, retained black rear panel, frame cameras C, E and F, and the DownDraft 78 nozzle camera. The Onshape workspace is unchanged. The seven coloured solids in the STEP mark the proposed diffuser bodies in printer coordinates. All would use the same white light.

![Light positions](Layout.jpg)

## Placement and aiming

Use the printer's front display to identify left and right. Positive X goes right, positive Y goes back and positive Z goes up. Placement.csv uses the printer assembly's existing origin. The build-plate centre is X −195, Y 155.8. Dimensions below are in millimetres and refer to the centre of the emitting face. Angles are measured below horizontal.

| No. | Emitting length | Location | Aim |
| --- | ---: | --- | --- |
| 1 | 300 | Centred below and slightly forward of the top front 2020, 44 below frame top | 43° down toward the bed |
| 2 | 250 | Upper left, 30 outside the frame, 57 below frame top, ending clear of camera C | 33° down and inward |
| 3 | 300 | Upper right, 57 below frame top, slim profile between the open side and spool | 37° down and inward |
| 4 and 5 | 350 each | Outside the side openings, 20 beyond the frame sides, 30 in from each end. Centre at Z −187 | 10° down toward the centre |
| 6 and 7 | 100 each | Vertical, 18 outside both sides, 56 forward of the rear outside face. Z −210 to −310 | Across the printer and about 40° forward, onto the rear of the print |

The fixed low pair is 18.65 mm above the first-layer plane in the study, using a simulated nozzle gap of 0.20 mm. The saved level plate at Z −213.4 lies 26.4 mm below the same diffuser centres. Reference the fixed nozzle height when mounting. On the Trident the active layer stays near the nozzle while the bed drops.

**Start with 1–5 and the ring.** The low pair gets below the gantry and is the priority for bead monitoring. For full-object footage add 6–7. They provide light onto the growing walls when the bed descends. Avoid an upper bar across the inside of the rear panel. The CPAP service routes swept through the rear positions tested.

## While printing

Use broad opal faces over white COB strips or diffuse linear light modules. Aim for a single colour temperature around 4500–5000 K and CRI of at least 95 for the frame lights. The dimensions are luminous lengths. Use strips with compatible cut marks. The STEP contains rectangular space claims only. It omits mounting tabs, hardware, baffles and wiring. Mount from stationary extrusions. Check the slim upper-right profile against spool removal and leave access for the plate and side blowers.

1. Start with the three upper diffusers at equal apparent brightness. Run both low side fills steadily. Use the lowest setting on the six-LED nozzle ring that resolves the bead without a white flare on the heater or sheet. Confirm the ring's actual electrical interface before choosing its separate driver.
2. With the frame cameras live, shield direct emitter views using short matte-black lips or louvres. The model assumes cutoff angles in Placement.csv. Set the lip by sight. A front lip should hide the source from the lenses while allowing light onto the bed. Use a top lip on each low fill to keep shallow rays out of the opposing lenses. Move or reduce any source creating a reflected stripe on a glossy surface.
3. Choose camera-tested, flicker-free LED drivers with software control. Suggested frame channels are front, upper sides, low left, low right and rear pair. Give the nozzle ring its own control. Lock exposure, gain and white balance separately per camera after testing in the final capture mode. Save presets on the host. Avoid changes with every head movement. If needed, slowly increase the rear pair as lower walls come into view.
4. Check the empty textured sheet, matte grey and glossy black samples. Review all feeds at the centre, edges and corners with normal fan speeds. Check for rolling bands, reflection hotspots, clipped whites and lost dark detail. Check fixture, wire and hose clearance cold before attempting motion, then validate the build at working temperature.

## What was tested

![Close-up geometric light paths](Nozzle%20shadows.png)

This historical simulation predates the current camera layout. The ray screen sampled 48 XY poses per head, with a model of the 78 cover and lens emitters, nozzle and ducts, frame, moving beam, camera assemblies and service geometry. The CPAP case uses modeled moving hoses. The Dual 4010 case uses a simplified cable path. The frame and bed derive from project motion-study meshes and omit some hardware revisions. No lighting parts were added to the live printer.

A light path means a sampled point faces the diffuser and has a clear direct ray to part of its emitting area within the assumed beam. Each frame bar uses 18 samples and counts once. The six small lens emitters together count once. The model includes a simple cosine and distance weighting for screening negligible contributions. It does not predict measured lux, contrast, reflections, softness, colour fidelity, exposure noise or perfectly even images.

* The flat plate used a 10 mm grid, giving 32,448 point and pose pairs per head. Two additional plate scenarios use ±12° tilt about X with the centre lowered.
* The nozzle test used a 10 × 10 mm patch sampled every millimetre, excluding the central point and points off the plate. There were 4,350 point and pose pairs per head. Two or more sources reached 98.28% with CPAP and 98.67% with Dual 4010 when the nozzle ring was included. The hidden point directly beneath the tip cannot be observed.
* The print test used the top and four walls of a centred 120 × 120 × 100 mm solid block. Direct paths.csv also reports the points visible in each frame camera. The block is a simple target. Overhangs, internal cavities and shiny or translucent materials can behave very differently.
* Screening the seven body envelopes showed about 8.4 mm minimum separation from the modeled fixed hardware, at the spool side. The sampled CPAP service envelopes cleared these bodies by at least 13.9 mm over 2,601 XY samples. These are geometry estimates before mounts, wiring and shields. This is not a clearance certification.

For background on soft multi-angle illumination see [Edmund Optics on diffuse illumination](https://www.edmundoptics.com/knowledge-center/application-notes/illumination/brightfield-illumination-with-dome-lights-for-machine-vision/). For short-exposure banding see [Basler's camera-light notes](https://docs.baslerweb.com/operating-information-%28basler-camera-lights%29).
