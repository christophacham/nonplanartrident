# Three WAGO 221-413s on the Trident centre rail

[Main printer](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/e1fc7d536dc0dd2fdafa8b66) · [20 Bed](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/2f66a79cf1aec021b9964c3c) · [28 Holder and hardware](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/d5f37783573146cdbc04711c) · [29 Placement feature](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/a1af40df7e39927553e0c19a)

The three-port option sits on the **right face of the centre 2020 extrusion**, 80 mm farther forward than the original option, away from the probe and its cable stay. Both follow the moving bed. The teal harness and its cable stay are unchanged. The three new connectors are unwired.

![The unwired three-port bank forward of the cable stay](Both%20holders.png)

In Main, filter the instance list by **413 -**. In tab 20, press **Shift + 6** for the bottom view. Double-click **WAGO 413 - three port option 1** and clear **Show three unwired connectors** to see the empty holder. Suppress that feature to remove the complete option. The shifted holder moves with the tilting rail. The wired two-port holder remains independent.

## Print one part

[Bambu Lab H2S project](H2S%20-%20WAGO%203x%20221-413.3mf) · [STL](WAGO%203x%20221-413.stl) · [STEP](WAGO%203x%20221-413.step) · [Empty carrier](Carrier.png) · [Loaded carrier](Three%20221-413.png)

The carrier measures 102 × 23.2 × 13.2 mm. Print it flat as supplied. The H2S project uses ASA, a 0.4 mm nozzle, 0.20 mm layers, four walls, six top and bottom layers, 26% gyroid infill and a 4 mm outer brim. The test slice estimated **8.44 g and 42 min 22 s** including preparation, with no supports. The project omits printer start and finish tones. Bambu Studio 2.9.2.65 returned success with no plate warnings. Its command-line parser flagged T65535 in the H2S AMS unload sequence. Re-slice in Bambu Studio with your actual nozzle, plate and filament. No sliced toolpath is included.

## Cold fit

1. Check the part number on your connectors. The [WAGO 221-413 data sheet, pages 3–4](https://static6.arrow.com/aropdfconversion/4b8d96a97ab091f2990e8fbf509b6dff58584f72/wago221413en.pdf#page=3) gives 18.8 mm width, 18.6 mm depth and 8.4 mm height. The three pockets each allow 19.4 × 19.15 × 8.73 mm under the lip, at 22.6 mm pitch. The models show closed levers and simplified entry holes.
2. With the machine unplugged and the bed independently supported, try one connector under the rail-side lip first. Its wire entries face outwards and its orange levers face down. Check that the housing seats and every lever opens freely. The four slots accept narrow ties around the fixed ends of the housings. Try one thin, heat-rated 2.5 mm tie per connector. The two interior slots each carry two tails. Keep the ties clear of the levers and ports.
3. Use two M5 × 10 button heads and two M5 T-nuts in the right slot of rail G. The screw axes are **86 mm apart**, at 24.59 and 110.59 mm from the front end of G towards the rear. The original holder has different screw spacing. Check fastener engagement and tool access.

**Fit prototype only.** The three ports in each 221-413 share one electrical potential. Keep line, neutral and protective earth on separate connectors. No rewiring is part of this option. The printed holder has no independent electrical or thermal rating. Check actual retention, temperature, strain relief and clearance before use. The magnetic bed still needs independent support during checks.

## Placement references

[Level](Forward%20WAGO%20413%20-%20level.step) · [Saved 15° tilt](Forward%20WAGO%20413%20-%20saved%20tilt.step) · [Arm clearance samples](Forward%20clearances.csv)

The new location clears the Mellow assembly by 27.15 mm in the exported model. The nearest sampled lower bound to the three Z arms is 12.04 mm. The sampled clearance check covers 10,801 orientations through 30°. It excludes travel under load, heat and open levers. Use the forward snapshots for installation. The earlier 28 STEP, 15° snapshot and Fit samples.csv describe the prior location. They are retained as original source references. Tab 29 applies the shift to tab 28. Avoid applying the 80 mm twice.

The [carrier source](Source/holder.py) and the printable part are unchanged. The M5 hardware references come from Voron Trident R2. See [Voron LICENSE](Voron%20LICENSE).
