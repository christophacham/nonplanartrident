# DownDraft 14 · Nonplanar waves

[Saved V14 toolhead](https://cad.onshape.com/documents/6e6c3492d7efc0a26e855068/v/3b7a1dd154e3f8e32a61b037/e/a7ff85bbf95e998897680908) · [Editable workspace](https://cad.onshape.com/documents/6e6c3492d7efc0a26e855068/w/2a4e674d63d1edcfdabb9fdf/e/a7ff85bbf95e998897680908) · [Cover solid](https://cad.onshape.com/documents/6e6c3492d7efc0a26e855068/v/3b7a1dd154e3f8e32a61b037/e/fe71e399e0431cfad293ece9) · [Original V13](https://cad.onshape.com/documents/6e6c3492d7efc0a26e855068/v/4d8223fe174abad50253344f/e/a7ff85bbf95e998897680908)

Print one cover. Retain the V13 fan, both 4010 ducts, hardware and silicone sock. The rear pocket is unchanged. The waves are through openings, so their apparent color comes from what sits behind them. The renders use a dark background inside the pocket to show the outline. No insert is required for this print.

## Files

- The STEP is a solid in assembly coordinates, made from the Onshape cover. The wave contours follow the [Nonplanar Slicer icon](https://nonplanarslicer.com/assets/fnps-BK5L07x6.svg), including the small point on the upper crest. The CAD mark spans 12.6 mm across its through cuts, with a 0.16 mm bevel at the front.
- The STL and 3MF use the existing V13 print mesh with the logo area rebuilt. Both are oriented face down. The STEP and print mesh are independent representations with matching logo dimensions. Use the supplied STL or project for printing.
- The reference cover and V14 both retain a modeled 27.31° all-direction cone. The modeled sock remains the limiting part at 20.15°. These are geometric contact angles. No change was made to the bottom screw recesses or the airflow passages.

## Trial slice

The Bambu Studio H2S project uses a 0.4 mm nozzle, ASA, 0.20 mm layers, four walls, 30% gyroid, an outer brim and no supports. The estimated total was 58 minutes and 10.74 g. All four wave openings remain separate across the 14 layers of the 2.8 mm face. The first-layer illustration shows a reconstruction of the local extrusion paths. The tightest solid strip measures about 0.86 mm at the face and 1.18 mm farther in.

Bambu Studio returned a successful slice with no plate warning. Its command-line log flagged the existing profile's T65535 end command and a graphics initialization problem. No machine G-code is included. Reslice with the actual printer and filament profile. Check the first layer, bridging and fastener seating on a test print. Physical fit and light distribution have yet to be tested.
