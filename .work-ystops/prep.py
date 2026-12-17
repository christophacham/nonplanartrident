from pathlib import Path
import os,csv
y=Path(os.environ['YF']);o=Path(os.environ['OUT'])
r=list(csv.reader((y/'Frame and lift BOM.csv').open(encoding='utf-8-sig')))
new=[
 ['Stops','Slotted angle','20 × 20 × 18, 3 mm thick, Ø5.5 and slot 5.5 × 12',6,'Generic L angle, 10 mm reference hole centres. Require flat outside face at post. Check supplier dimensions.'],
 ['Stops','Threaded stop post','M5 coupling nut, 8 across flats × 15 long',6,'Set a flat against the carrier. Mechanism is for passive overtravel retention only.'],
 ['Stops','Low head M5 × 8','Head Ø9.2 × 2.5 max',6,'Fasten angle to the side slot. Check screw seating and retention against twisting.'],
 ['Stops','Low head M5 × 12','Head Ø9.2 × 2.5 max',6,'Through horizontal leg into the M5 coupling nut. Check assembly access.'],
 ['Stops','Short hammer nut','M5 slot 6, installed width along slot 5.8 mm',6,'Check the inner rear slot nut is fully supported at the end of the extrusion.'],
 ['Rear','Round spacer','5.3 ID × 10 OD × 9',2,'Left-hand rear loom stay only.'],
 ['Rear','Button screw','M5 × 20',2,'Left-hand rear loom stay through independent 9 mm spacers.']]
with (o/'Frame and lift BOM.csv').open('w',encoding='utf-8-sig',newline='')as f:
 w=csv.writer(f);w.writerows(r[:6]+new)
 for z in r[6:]:
  if z[0]=='Side stops': continue
  if z[1]=='T-slot nut' and z[2].endswith('M5'): z[3:]=[10,'6 hub + 2 cable stay + 2 rear bar. The six stop hammer nuts are counted separately.']
  w.writerow(z)
s=Path('../.work-yframe/guideY.py').read_text().replace('Y-frame.png','Rails and stops.png').replace('View from above.png','Stop pair.png').replace('Exploded.png','Rails and stops.png').replace('Tilted bed.png','Under the bed.png')
s=s.replace('The teal strips catch the carriage pads at each end of travel.','Two short stop posts per rail catch the carrier pads at the ends of travel.').replace("('Two side strip screws','34.95 and 81.95','52.00 and 99.00','Both side slots')","('Stop centres','6.95 and 104.45','24 and 121.5','Side slots, see page 3')")
s=s.replace('Rear is up in this view.','Orange posts catch the carrier.').replace("L,124,278,248","L,124,278,248")
s=s.replace("sub(L,563,'Fabrication details')","sub(L,563,'Six identical stops for three rails')")
s=s[:s.index("block(L,584,B,")]+"""block(L,584,B,'Each uses a 20 × 20 × 18 mm slotted angle, a short M5 slot-6 hammer nut and two low-head M5 screws. Use the 8 mm screw in the profile. Fit an M5 × 15 coupling nut (8 mm across flats) under the angle with the 12 mm screw. Check the selected stock angle and screw heads against the model.',9.8,13.6,maxrows=4)
"""+s[s.index("box(L,659,B,"):]
s=s.replace("image(views/'Rails and stops.png',L,115,272,254,u['C'])","image(views/'Stop pair.png',L,113,B,216,u['C'])").replace("image(views/'Under the bed.png',318,122,241,219,u['B'])","")
s=s.replace("image(views/'Stop pair.png',L,124,278,248,u['A'])","image(views/'Under the bed.png',L,124,278,248,u['A'])").replace("Orange posts catch the carrier.","Guide and carriage on the underside.")
s=s.replace('Use 6 mm spacers between each strip and extrusion. Fit M5 × 14 buttons except for the two M5 × 20 screws shared with the left rear cable stay. Check both end pads touch before either seal reaches the rail end.', 'Face both front stops out to the sides of the bed. On the rear arm, use the left slot at the outer end and the right slot at the inner end. Align the flats with the pads. Verify about 2 mm of vertical overlap.')
s=s.replace('Mount the upper accessory bar with two M5 × 18 screws. Reuse the wired 412 bank and probe. The spare 413 bank is omitted. Reroute and secure the probe lead before any powered test.', 'Keep both M5 × 18 bar screws. Use two M5 × 20 screws with 9 mm spacers at 52 and 99 mm on the rear left for the cable stay. Check the nut sits fully in the slot. Reroute the probe lead.')
s=s.replace('3.55 mm','3.05 mm').replace('Check the actual guide fits, heat, load, hub slip and repeated return to level before powered use.', 'Test retention, bracket slip and seal clearance with a supported, unpowered slide. The posts are not rated for a motor-driven impact.')
s=s.replace('Y-FRAME\'', 'Y-FRAME   /   COMPACT STOPS\'')
Path('guide.py').write_text(s)
