# Trident R2 250 · Bambu spool and PTFE guides

[Main](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/e1fc7d536dc0dd2fdafa8b66) · [Saved V32](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/v/b61abb5644124f9acc877b36/e/e1fc7d536dc0dd2fdafa8b66) · [Part Studio 43](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/4c92f78fdff16f2a4280562e) · [Explore 121 positions](Travel.html)

Open **00 Trident R2 250** and select the named view **43 - PTFE and CPAP clips**. The new feed is one rigid instance with nine parts. The existing spool holder, side guide, rear plate, head, hose, electrical umbilical and its red clips remain unchanged. Hide or suppress **43 Bambu 1 kg and PTFE** to remove the whole addition from the view.

![PTFE tube above the corrugated hose and black cable](Close.png)

## Fit the two red guides

1. Print two identical parts flat as supplied. [3MF pair](PTFE%20guide%20pair.3mf) contains both instances. The [STL](PTFE%20snap%20guide%20-%20print%202.stl) contains one. The 3MF is geometry only. Select your own printer and material profile. For an initial test, use a tough ASA or ABS, 0.4 mm nozzle, 0.20 mm layers and four walls. Deburr the slide channels and try the fit on scrap tube and hose before installation.
2. Starting at the **rim of the cut-end boot on the toolhead**, measure along the relaxed CPAP hose centreline. Put guide A at **120 mm** and B at **212 mm**. The order from the head is black cable saddle at 74, PTFE at 120, black cable at 166, PTFE at 212 and black cable at 258 mm.
3. Snap each large jaw around the hose between the original saddles. Rotate the small jaws toward the top of the loop. The first points slightly outward and the second slightly inward, as in the photo. Snap the teal PTFE into the small jaws. Check that the hose stays round and the guides can pivot. Let PTFE slide freely through both guides. The black cable needs about 2 mm of sideways give where it passes them.
4. Each guide is 5.6 mm wide, with a 19.72 mm seat for the nominal 19 mm rib crests, a 4.92 mm guide for 4 mm PTFE and a 3.44 mm snap opening. The two channel axes are 14.8 mm apart. No screws, inserts, adhesive or zip ties are required. Actual snap retention, hot creep and wear still need a print test.

## Fit the tube and spool

The [Bambu PTFE specification](https://bambu-lab-global.myshopify.com/products/ptfe-tubes) is 4 mm OD and 2.5 mm ID. Use one continuous tube. **910 mm is the CAD length.** Start with 950 mm and keep the surplus at the spool end until the corner checks are complete.

| Station from the spool-side mouth | Distance along the tube |
|---|---:|
| Side clamp centre | 12.8 mm |
| Rear cover inner face, Y 400 | 428.8 mm |
| Just inside the panel, Y 399 | 429.8 mm |
| Start of the straight collet approach | 894.7 mm |
| End seated in the Nebula | 910.0 mm |

Feed the tube through the standard side clamp, around the rear-right corner, then through the existing angled rear port. Allow roughly 86 mm behind the bare frame for the modeled curve, plus working room. Inside, pass under the returning hose at the rear, sweep around the same left-hand loop, and enter the extruder vertically. Keep the last 15 mm straight. Seat the tube to the actual stop. The model represents approximately 4.9 mm of insertion. Trim the spool-side end only after the cold check. Avoid cutting the CPAP hose to these dimensions.

The reel sits on the PTFE wear strip of the stock right-hand spindle. Feed from the top toward the side clamp. The red 1.75 mm strand and wound surface are reference geometry. The small display clearance between the two reference strands is intentional. Thread one continuous strand in the real machine.

The spool is a recreation of the Bambu Lab 1 kg reusable spool based on the [200 × 67 mm envelope and 55 mm bore](https://www.xemstudio.com/objects/bambu-lab-reusable-spool-1-kg-high-temperature/) and [Bambu reusable spool reference](https://bambulab-eu.myshopify.com/products/bambu-reusable-spool). Flange perforations, refill and winding are representative. The internal twist lock is omitted. Use a real spool for printing.

## Clearance and limitations

Onshape found no overlap between the clipped feed and the installed hose assembly or stock holder in the centred pose. The final check at the inlet reported only a pre-existing overlap between the original filament and the Nebula model. The new strand and PTFE were clear. The holder includes a nominal 0.02 mm display gap over the PTFE wear strip. The physical reel rests there.

The [fit table](Fit%20data.csv) contains the saved pose followed by an 11 × 11 grid at 25 mm spacing. Dimensions are millimetres. Separate fitted splines model the hose, cable and tube with the two new guide stations. In this study the tube can move axially and the clips can turn. The model allows the black cable to shift by up to 1.9 mm locally. The moving spline from the end of the vertical approach to the inner panel varied from 464.5 to 466.7 mm. Check that a little tube can feed through the rear port. These are individual candidate shapes. They do not establish the physical path between samples or predict forces.

| Tight locations | Smallest modeled value |
|---|---:|
| Tube to hose ribs | 1.33 mm |
| Tube to black cable | 1.74 mm |
| Tube to existing saddle web envelope | 0.22 mm |
| Tube to nominal flush top at X 100, Y 250 | 0.56 mm |
| Tube bend radius at X 75, Y 250 | 24.8 mm |
| Clearance in a new guide at X 25, Y 75, close-case mesh check | 0.06 mm |

The new guides have about 0.36–0.42 mm radial tube clearance in the centred model. The closest angled poses can use almost all of it. Treat rubbing, lifting of a clip or binding as a failed fit. Try a single clip first. Check the inlet with a nearly empty reel too.

With power off and the bed independently supported, slowly check the accessible corners, diagonals and reversals by hand. Retain the existing 39E front-left keepout and cutter entry procedure. Grid coordinates do not authorize travel through that keepout. Check for kinks, clip movement, free filament pull and strain at the collet. Test with the actual lid if fitted. A flush lid has too little modeled margin to assume reliable clearance. Allow extra height if it rubs. No motion commands, electrical changes or physical tests are included.

[Overall installation](Installed.png) · [Tube and clips](Clipped.png) · [Rear loop](Rear.png) · [Spool takeoff](Spool.png)

The renders show selected surrounding CAD for clarity. Source/build.py rebuilds the nine solids from the two included coordinate files using CadQuery 2.8, NumPy and SciPy. Run it inside a copy of Source. It writes the STEP assembly and single printable guide there.
