from pathlib import Path
import os, csv
old=Path(os.environ['OUT'])
cp=Path(os.environ['CP'])
fs=next((old/'CAD').glob('5D*.fs'))
t=fs.read_text().replace('size(solids)!=262','size(solids)!=250').replace('the 262 bodies','the 250 bodies').replace('slide < -35.7 || slide > 16.2','(i == 2 && (slide < -48 || slide > 15)) || (i != 2 && (slide < -37.5 || slide > 25.5))')
(cp/'CAD'/fs.name).write_text(t)
src=old/'Frame and lift BOM.csv'
rows=list(csv.reader(src.open(encoding='utf-8-sig')))
rows=[r for r in rows if r[0]!='Stops']
for r in rows:
    if r[1]=='T-slot nut' and 'M5' in r[2]:r[4]='6 hub + 2 cable stay + 2 rear bar.'
    if r[1]=='T-slot nut' and 'M3' in r[2]:r[3]='21';r[4]='12 rail + 3 bed + 6 stops. Check asymmetric T-nut orientation in guide.'
rows[6:6]=[['Stops','Rail stop','Printed, 18 × 10.3 × 5.25, file 02','6','Two per MGN12 rail. Print flat with recess up.'],['Stops','Button head screw','M3 × 8, head Ø5.7 × 1.65 max','6','One per cap. Use M3 T-nuts included in Frame total.']]
with (cp/src.name).open('w',newline='',encoding='utf-8-sig')as f:csv.writer(f).writerows(rows)
t=Path('../.work-ystops/guide.py').read_text().replace("os.environ['OUT']","os.environ['CP']").replace('COMPACT STOPS','RAIL CAPS').replace('Two short stop posts per rail catch the carrier pads at the ends of travel.','An identical printed cap at each end keeps the short carriage on its rail.').replace("'5.45','22.50'","'9.45','16.00'").replace("'17.95','35.00'","'21.95','28.50'").replace("'Stop centres','6.95 and 104.45','24 and 121.5','Side slots, see page 3'","'Stop screw centres','5.05 and 113.85','11.60 and 120.40','Bottom slot, see page 3'")
t=t[:t.index("sub(L,563,")] + """sub(L,563,'Print six rail stops')
block(L,584,378,'Place the flat face on the print bed with the screw recess up. Use one M3 × 8 button screw and one M3 slot nut per cap. Keep the four rail screws recessed in the rail. The notched side of each cap faces its rail end.',9.8,13.6,maxrows=4)
image(views/'Rail stop.png',433,547,123,101)
box(L,659,B,118,ochre)
text(L+12,680,'Orient the slot nuts before fitting the rail',10.7,True,red)
block(L+12,700,B-24,'Use the R2 M3 slot nuts with the off-centre hole. Point the long end of each cap nut toward the rail. Point the long end of each outermost rail nut toward the middle of that rail. Check that the nuts sit fully inside the profile and the screws clamp without bottoming out. Nominal clearance at the rear inner nut is 0.6 mm.',9.75,13.8,red,5)
c.showPage()
header(3,'ASSEMBLY AND CLEARANCE','Fit one rail before printing the set','The orange stops bolt directly into the slot beyond each end of the guide. Their short sides straddle the rail. They retain the carriage when handling the bed and should stay clear during printing.')
image(views/'Rail caps.png',L,116,B,229,u['C'])

""" +t[t.index('link(45,371'):]
t=t.replace('Face both front stops out to the sides of the bed. On the rear arm, use the left slot at the outer end and the right slot at the inner end. Align the flats with the pads. Verify about 2 mm of vertical overlap.','Centre each stop on the rail with a 0.15 mm end gap. Check both tabs catch the block before it runs off. The model leaves just 0.66 mm of rail at contact. Check the real block, seals and screw heads.').replace('The closest calculated stop margin was 3.05 mm.','The minimum calculated gap to a stop was 1.85 mm.').replace('Test retention, bracket slip and seal clearance with a supported, unpowered slide. The posts are not rated for a motor-driven impact.','Support the bed and check retention and fork clearance by hand with power off. Avoid driving the carriage into a stop. A powered impact could break the printed cap.')
Path('guide.py').write_text(t)
