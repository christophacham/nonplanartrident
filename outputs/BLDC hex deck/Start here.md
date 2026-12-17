# Trident 250 • Integrated BLDC hex deck

[Installed in the Trident](https://cad.onshape.com/documents/f688ff33b8678fbfb41f7450/w/d92d8f0d6d461e6ec3d0d715/e/23c834322f5557e6bf6581bd) · [Four-part Studio](https://cad.onshape.com/documents/f688ff33b8678fbfb41f7450/w/d92d8f0d6d461e6ec3d0d715/e/7a06d7e3ec64a7d379b20834) · [Interactive fit viewer](Trident%20fit%20viewer.html) · [Fit report](Fit%20report.md)

![Full bay and BLDC mount](Installed%20deck.png)

The orange highlight shows the two reinforced ribs and four posts printed into 01. Use all four pieces from this set. Omit the old separate knob pod, electronics mounting plate and chamber deck. All four posts stay on the same part. The front joint turns around the pod footprint. The board can be removed without unbolting the deck.

## Check your physical controller first

Open **BLDC fit sample - H2S.3mf** for a full-size 56.5 × 51.5 × 36.9 mm sample cropped from 01. It takes about 19.2 g ASA and 1 h 20 min. This separate project is optional. The sample is also supplied as an STL.

- Compare your board's holes against the four seats on a 41 × 34 mm rectangle. Check the underside of the board against the ribs and make sure the connectors have room to plug in.
- Test a Ø5 × 4 mm Voron M3 insert on the sample. A Ø4.4 mm pilot runs 5.2 mm down from the top, with a Ø3.5 mm screw clearance to 9 mm total depth. The four posts seat the board 36.9 mm from the flat chamber face. The ribs end 4.9 mm below the board.
- Check the physical knob and shaft against the side skirt. The viewer's **Board gauge** is a size assumption only. The actual module and knob were absent from the available assembly. Choose the board screws based on the actual board stack, available thread engagement and tip clearance.

## H2S plates

Use **BLDC hex deck - H2S - 8mm.3mf** for the wider outer brim, or the 4 mm project for extra bed clearance. Both contain the same four production parts. Start with the flat chamber side down, a 0.4 mm nozzle, Bambu ASA, textured PEI, 0.20 mm layers, four walls, five top and bottom layers, 22% gyroid and supports from the build plate only. Keep the cable passages empty.

| Plate | Contents | 8 mm brim | 4 mm brim |
|---|---|---:|---:|
| 1 | Optional tie and joint tests | 28.7 g · 1 h 27 min | 28.2 g · 1 h 25 min |
| 2 | 01 Controller + BLDC and 03 Front corner | 258.2 g · 10 h 46 min | 257.1 g · 10 h 42 min |
| 3 | 02 Power and 04 Rear corner | 304.7 g · 12 h 06 min | 303.9 g · 12 h 03 min |
| **Production** | **Plates 2 and 3** | **562.9 g · 22 h 52 min** | **561.0 g · 22 h 45 min** |

![First layer fit with an 8 mm brim](H2S%20layout.png)

## Hardware and assembly

| Location | Hardware |
|---|---|
| Six centre joints on 02 Power | 6 × Voron M3 inserts, Ø5 × 4 mm |
| Four BLDC seats on 01 | 4 × Voron M3 inserts, Ø5 × 4 mm |
| Front and rear joints | 6 × M3 hex nuts, 5.5 mm across flats |
| Panel joints | 12 × M3 × 8 mm, 90° countersunk screws |

Allow extra inserts for samples. Other frame and electronics fasteners are separate. Check the fit of the nut and insert joints on plate 1. Remove ledge supports, then heat-set the ten inserts flush with their seats and allow them to cool. Lay 01 on its smooth side. Fit 03 over the front lip, place 04 at the rear and lower 02 over the three lips. Seat three nuts in 03 and three in 02. Start all screws from the smooth face. Check flatness, square edges, head recess and tip clearance before tightening evenly.

![Hardware map](M3%20assembly.png)

## Wiring

Each of the 218 hexes has at least one of the 499 tie passages. Feed a flexible tie tail down one ramp under a marked wall and back out on the neighbouring ramp. Lay the cable along the wall, loop the tie around it and close the tie on the electronics side. Thread ties under the pod and boards before fitting the hardware. The seven-cell sample is on plate 1. Nominal width is 4.8 mm with 2.6 mm throat height for ties up to 3.6 mm wide.

![Marked cable paths](Routing%20map.png)

Use the [fit report](Fit%20report.md) for the scope of the calculations and physical checks. The [CadQuery source](CAD%20source/README.md) rebuilds the solids and test pieces. The STEP uses the printer's assembly coordinates.
