# Custom mounts on the Trident R2 250

16 December 2026 · [Working assembly 00](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/e1fc7d536dc0dd2fdafa8b66) · Hybrid V2 and Dual 4010 selected

**The custom frame attachments still use a mixture of M3 and M5.** The seven V47 mounting pairs are M3. Looking only for “M5” in part names misses generic Eco and power-supply parts and holes without hardware. This inspection covered the live assembly tree, saved assembly solids, frame hardware coordinates, and the project’s mounting instructions. CAD dimensions below are in mm. No CAD edits were made.

## M5 frame locations outside the bed

| Group | Qty | How to locate them | Evidence |
|---|---:|---|---|
| 41 Eco Turbo bracket | 3 | Lower rear rail at X −105.51 and −49.17, Y 390. Centre upright at Z −414.51 | Internal cradle 16 has Ø5.4 passages and Ø10.5 head pockets. The [mount instructions](../../../Dual%20Part%20Cooling/Eco%20Internal%20Mount/README.md) call for M5×10 and M5 T-nuts. Those three pairs are specified, not shown as complete hardware in 41. |
| 41 rear PTFE inlet cover | 2 | Top rear rail at X −258.32 and −131.72, Z −30 | Parts 20/24 have Ø5 shanks. Parts 22/25 have Ø5.01 bores. Cover 23 has Ø5.5 holes. All are present in Main. |
| 53 rear-left WAGO 221-415 carrier | 2 | Rear X −282.21 and left Y 302.4 at Z −510 | [Carrier 2784](../WAGO%20placement/Read%20me.md) uses 2779/2781, both Ø5 shanks. Matching frame nut references 1239 and 1277. This is a retained R2 carrier in the custom bay. |
| 51 side skirt centres | 2 | One per side, Y 195.0 left and 195.37 right | Ø5.4 holes and Ø9.9 head recesses on the [installed skirt pair](../Direct%20fan%20skirts/Integral%20skirts%20-%20installed.step). The underside slot nuts 1293 and 1335 align with these positions. Centre screws were not separately confirmed. |
| 14/51 corner foot interfaces | 4 | One per corner, underside of the two side rails, near Y 19 and 371 | The four original frame screws, M5×10, and frame nut references 1273, 1299, 1311 and 1365 are retained. The custom front corner bodies retain the Ø5.4 holes. The foot-to-corner heat-sets are separate from the T-nuts. |

These are 13 positions to review, including four inherited foot joints. The last eight nuts are already included in the earlier shared-frame register. Do not add the entire table to the previous total. The first five were missed by the name-based count. The two stock spool-holder nuts are outside this custom review.

![Eco frame and fan connections](Eco%20mounting%20points.png)

## M3 and other attachment types

| Assembly | Finding |
|---|---|
| 20F cable housing | Four M3×10 and four M3 slot nuts active. Two each at upper and lower rear crossbars. V47 supersedes the [original M5 instructions](../Inside%20bed%20cable%20cover/Read%20me.md). |
| 39F Dual 4010 fixed stop | Two M3×10 screws with two M3 slot nuts. [Current files](../39F%20Fixed%20stop/Read%20me.md). |
| 42B rear saddle | One M3×10 and one M3 slot nut. The three floating guides are snap clips. [Current files](../42B%20Braided%20umbilical/Read%20me.md). |
| 39E CPAP Crossbow dock | Two M3×12 and two M3 roll-in nuts, from the [dock design](../Crossbow%20M3%20option/Read%20me.md). Alternative to 39F. |
| 40B side blower ducts | Three Ø3.7 frame holes with Ø7 head seats per side. M3-compatible, six positions. The six T-nuts were not confirmed as modeled. Fan-to-duct fasteners are three M3×40 per side into heat-set inserts. |
| 41 Eco blower and cuff | Three M3×8 into the blower and one M3×6 into a cuff heat-set. Neither joint uses T-nuts. |
| 41 CPAP anchor | Part 21 has a Ø3.4 clearance and Ø6 head seat on rear crossrail D. M3-compatible. See conflict below. |
| 51E front and 51 skirts | Four Ø3.44 frame holes at ±86 and ±147 from centre. Rear grille has four Ø3.2 holes with M3 shanks. Side skirts have two Ø3.4 outer mounts per side in addition to the M5 centres. Check alignment of actual movable nuts, especially the two inner front positions. |
| 72 and 73 cameras | Two M3×8 and matching M3 slot nuts per camera. [Three upright brackets](../IMX415%20CEF/Read%20me.md) plus [one rear bracket](../Rear%20camera%2073/Read%20me.md) give eight pairs. |
| 30A/30B, 31–35 and SHT36 | Carriage and toolhead hardware. No direct 2020 T-nut mounting found on the heads. |
| 42/42A, 43 | Hose saddles, feed clips and rear bonded restraint. Spool hardware belongs to the stock chassis. |
| 50, 52–56, 65 and 69 | The twelve deck panel joints use M3 heat-sets. The six low-profile supports use the extrusion slots as clips. The display, Pi, bay equipment, fan inserts, cable ties and DC tray do not establish additional T-nut pairs. The 53 WAGO exception is listed above. |

## Fit issue to address before printing

The Dual 4010 assembly tree showed both **41 → 21 Eco hardware** and **42B → 01 R2 rear saddle** active. The first matches the [original CPAP anchor](../../../Dual%20Part%20Cooling/Eco%20Internal%20Mount/Trident%20R2%20Center%202020%20CPAP%20Anchor.step). Their mounting axes on D are at X −142 and −140.6 respectively. The saved [41 STEP](../41%20Eco%20blower%20and%20PTFE.step) and [42B STEP](42B%20Braided%20umbilical/42B%20Dual%204010%20-%20braid%20and%20guides.step) intersect by about 1,442 mm³ in the local solid check. Confirm the in-context positions before fitting. The CPAP anchor should follow CPAP, while 42B should follow Dual 4010. Leave the shared umbilical and blower cradle in place.

## Separate moving-bed exceptions

These are excluded from the 13 frame locations. Both T-frame options use two M5 T-nuts for each of the wired 412 holder, spare 413 holder and bed cable stay. The Hybrid V2 adds three ball support nuts, giving nine. R2 mounts add six support nuts instead, giving twelve. Both also use M3 plate and probe hardware. The T-joint screw is a tapped connection. [Earlier inventory](M5%20register.csv).

Separate studies are excluded from assembly 00 totals. V3 specifies three M4 lower-slot nuts, V4 six M5 bridge nuts and the compact Y-frame BOM ten M5 and 21 M3 slot nuts. The developing side-clamp study also contains M5 hardware. Older servo and wiring alternatives remain suppressed. Recheck the actual selected study before ordering.

This is an interface audit, not a purchase list. A hole size alone establishes compatibility only. The correct slot profile, engagement and strength still need verification for any redesign.
