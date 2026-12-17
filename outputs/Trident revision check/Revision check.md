# Trident revision check • 13 December 2026

The [live Onshape assembly](https://cad.onshape.com/documents/f688ff33b8678fbfb41f7450/w/d92d8f0d6d461e6ec3d0d715/e/23c834322f5557e6bf6581bd) uses the earlier R1-style Z mounts, idlers, XY joints and A/B drives. The printer has custom nonplanar bed and cooling assemblies. Its document name does not establish its mechanical revision. The local Voron-Trident CAD folder contains the official R2 design.

![Z mount comparison](Trident%20Z%20mount%20comparison.png)

The comparison highlights the mounts in colour. It shows the current exported bracket with the saved motor reference on the left and the two official R2 assembly views beside it. The lead screws are cropped, and fasteners are omitted for clarity.

## How the revision was identified

I exported the three mounts, ten gantry solids, three motors and three lead screws from the current Onshape fit-check assembly. I compared the printed parts to the official [R1 tag](https://github.com/VoronDesign/Voron-Trident/tree/VTr1-20260531/STLs) and [R2 tag](https://github.com/VoronDesign/Voron-Trident/tree/VTr2-20260624/STLs). The [official release notes](https://github.com/VoronDesign/Voron-Trident/releases/tag/VTr2) describe the in-frame stepper mounts, new idlers and gantry changes. The [June follow-up](https://github.com/VoronDesign/Voron-Trident/pull/207) is included in the R2 CAD used here.

The official main branch and the local checkout both pointed at 7fcb3257 at the time of the check. The official STEP archive was identical in that checkout and VTr2-20260624, with Git blob 0e1dba2fac96c53a8e235cfa0cabaccfbc408451. The local downloaded STEP archive also matched. The CAD assembly in the local repository and the reference parts in the Onshape fit check are different sources.

## Measurements in millimetres

The table lists the three bounding dimensions shortest first to allow for different print orientations. Each comparison also sampled 1,100 points on the corresponding R1 STL and measured their distances from the aligned live surface. For every part, 95% of those sampled points were within 0.01 mm of the live geometry. This identifies the design family without claiming identical files. The R2 idler uses a different housing and insert arrangement, so the same housing appears for both R1 idler halves.

| Live part | Live CAD | R1 reference | R2 reference |
|---|---|---|---|
| Left front Z mount | 12.00 × 69.50 × 70.40 | 12.00 × 69.50 × 70.40 | 21.40 × 62.00 × 62.00 |
| Right front Z mount | 12.00 × 69.50 × 70.40 | 12.00 × 69.50 × 70.40 | 21.40 × 62.00 × 62.00 |
| Rear Z mount | 28.00 × 77.40 × 85.80 | 28.00 × 77.40 × 85.80 | 21.40 × 56.00 × 78.00 |
| Right XY upper | 16.00 × 48.02 × 51.52 | 16.00 × 48.02 × 51.52 | 16.00 × 48.84 × 53.00 |
| Right XY lower | 34.00 × 48.02 × 55.30 | 34.00 × 48.02 × 55.30 | 25.00 × 48.84 × 56.00 |
| Left XY upper | 16.00 × 48.02 × 51.52 | 16.00 × 48.02 × 51.52 | 16.00 × 48.84 × 53.00 |
| Left XY lower | 34.00 × 48.02 × 55.30 | 34.00 × 48.02 × 55.30 | 25.00 × 48.84 × 56.00 |
| Front idler B | 12.00 × 46.00 × 49.50 | 12.00 × 46.00 × 49.50 | 37.00 × 42.00 × 56.50 |
| Front idler A | 20.00 × 46.00 × 49.50 | 20.00 × 46.00 × 49.50 | 37.00 × 42.00 × 56.50 |
| B drive upper | 15.00 × 52.00 × 116.17 | 15.00 × 52.00 × 116.17 | 16.00 × 54.00 × 116.00 |
| B drive lower | 17.00 × 52.00 × 116.17 | 17.01 × 52.00 × 116.17 | 16.00 × 54.00 × 116.00 |
| A drive upper | 15.00 × 52.00 × 116.17 | 15.00 × 52.00 × 116.17 | 16.00 × 54.00 × 116.00 |
| A drive lower | 17.00 × 52.00 × 116.17 | 17.01 × 52.00 × 116.17 | 16.00 × 54.00 × 116.00 |

## Consequences for the custom printer

I aligned the official R2 STEP to the installed frame using the same deck edges and chamber plane. I measured the lead-screw axes from the cylindrical features on the screws. Positive changes below run toward the rear of the machine.

| Lead screw | Installed front-to-back coordinate | R2 coordinate | Change |
|---|---:|---:|---:|
| Front left | 31.997 | 35.995 | +4.0 |
| Front right | 31.996 | 35.996 | +4.0 |
| Rear | 350.116 | 357.984 | +7.9 |

The two front motor bodies also sit about 17 mm lower in the R2 model and the rear one about 16 mm lower. Check the nonplanar bed arms, nut centres, rail mounting faces, Z stroke and end stops as a set before swapping parts.

I compared the [BLDC deck](https://cad.onshape.com/documents/f688ff33b8678fbfb41f7450/w/d92d8f0d6d461e6ec3d0d715/e/7a06d7e3ec64a7d379b20834) against the original mounts and the R2 motor geometry at all three stations. The nominal R2 mounts and covers had no solid overlap with the deck. The tightest measured separation between the R2 right mount and the raised BLDC base was 0.50 mm. That is a static CAD result. It does not establish printed tolerances, knob clearance, wiring or travel. The R2 bare panel has 221 mm² more material in plan than the older stock panel, despite matching outer dimensions.

The earlier BLDC fit-check assembly still represents your current custom printer. A complete R2 conversion would require a separate fit check. No Onshape geometry, assembly placement or production print files were changed in this verification.
