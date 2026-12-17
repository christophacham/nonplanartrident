# R2 250 · Nonplanar side ducts

[Balanced twin 12032 in Onshape](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/32df787d6a5d08deab38a233) · [Feature Studio 40A](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/a01615815923ef76e4b05663) · [Full assembly](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/e1fc7d536dc0dd2fdafa8b66)

The central Nonplanar mark is 37.8 mm wide. The left grooves follow a high, sweeping curve. The right trio rises from a lower point. The staggered ends and the rounded center logo print as part of the housing. All ten grooves are 1 mm deep. The fan pockets, air passages and mounting points retain their geometry. The preview shades the grooves for clarity. Print the part in one color.

![Recessed Nonplanar waves](Wave%20detail.png)

## Adjust both ducts

In **40 Balanced twin 12032**, double-click **R2 Nonplanar duct waves 1** to change the central mark width or the shared recess depth on both housings. Suppressing it restores the chevrons and straight grooves. The supplied print files reflect the default dimensions.

## Fan attachment

![Three mounting positions and screw section](Fan%20mounting.png)

With the intake facing you and the outlet up, the screws go through the upper left, lower left and lower right holes. The two fan references and both duct bodies were checked together. The six nominal screw axes align. The fasteners are illustrated here and are absent from the Onshape cooling parts.

The original design calls for three M3 × 40 button heads per fan. Each screw passes through a 2 mm washer stack and a 32.2 mm fan boss into a flush M3 heat-set insert in the print. The project specifies 5.7 mm-long inserts in Ø4.10 mm pilot holes, 6.1 mm deep including the entry chamfer. The nominal projection of 5.8 mm leaves 0.3 mm before the bottom of the hole. The printed back skin at each hole is only 0.5 mm thick. Check the screw projection with your physical fan and washers before tightening.

The 5 mm OD × 4 mm Voron inserts used on the deck are a different size. Confirm the insert supplier's recommended bore and test the fit before using them here. This styling revision keeps the existing fan pockets intact.

## Print twice

Run the same H2S plate twice, flat back down and waves up. Turn the second duct 180° about the printer's vertical axis for installation. No mirroring is needed. The STL and STEP are in print orientation, in millimeters. Each part measures 294.5 × 232 × 43 mm.

The H2S trial used ASA, a 0.4 mm nozzle, 0.2 mm layers, 4 walls, 5 top and bottom layers, 40% gyroid, a 6 mm outer brim and supports off. Bambu Studio estimated 23 h 23 min and 481 g for one duct. All ten recesses remained separate on layers 198–202. Both Onshape solids have at least 2.5 mm of material behind every recess. The minimum gap between the curved shoulder grooves is 3.74 mm.

Bambu Studio completed the slice with no plate warning. The command-line log flagged T65535 in the profile's AMS unload sequence. The 3MF is an editable project. Reslice it using your current printer and filament settings. No machine G-code is included. Physical print quality and fit remain untested.
