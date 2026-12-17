import json,csv,os,subprocess
from pathlib import Path
from decimal import Decimal as D
out=Path(os.environ['OUT']);d=json.loads(Path('cartdata.txt').read_text())
rows=[
(10,'Rail and short block','100 mm + MGN12C',1,3,1,'Guide','One rail and one short block per unit. Check the four rail holes at 25 mm pitch. Only the short C block fits the 15 × 20 mm clamp pattern.'),
(3,'Rail screws','M3 50pcs / 8mm / 12.9 Class steel',4,12,50,'DIN 912','Four socket heads per rail. Slide the carriage aside to reach each pair. Seat the heads below the running surface.'),
(1,'Clamp screws','M3 50pcs / 20mm / 12.9 Class steel',4,12,50,'DIN 912','Four screws pass through the top clamp and lower seat into the carriage. Check the 3 mm nominal thread engagement.'),
(8,'Threaded steel ball','Outer diameter 16mm / Inner diameter M5',1,3,1,'Verify','Confirm the 8 mm flat, 15 mm overall height and at least 7 mm of usable M5 × 0.8 thread. The seller lists the diameter and thread only.'),
(9,'Flat-point set screw','M5(20PCS) / 30mm',1,3,20,'DIN 913','The stud enters the ball about 6.5 mm. With both spacers fitted, 5.5 mm should remain for the M5 slot nut. Check for bottoming.'),
(7,'Round steel sleeve','5x7x8mm(5Pcs)   •   trial option',1,3,5,'Verify','The stock bore is 5 mm. Request 5.4 mm ID × 7 mm OD × 8 mm long to match CAD, or check the stock sleeve passes freely over the M5 stud.'),
(4,'Threaded hex spacer','M5x8x10mm 2pcs',1,3,2,'Through thread','Order two packs for four spacers. Confirm M5 all the way through, 8 mm across flats, 10 mm long. A male-ended spacer will not work.'),
(2,'Heat-set inserts','30pcs / M3 × 5 × 4 mm',8,24,30,'Brass','Each arm uses four inserts under the rail and four at the T8 flange. Verify 5 mm outside diameter and 4 mm length. Test a pilot before installation.'),
(0,'Lower-slot T-nuts','50pcs / 2020 - M5',1,3,50,'If needed','Reuse the three M5 slot nuts if available. The 50-piece pack is optional. Check that the slot profile matches. M3 slot nuts serve a different joint.')]
items=[]
def money(s):return D(s.replace(' kr','').replace(',','.')) if s else D('0')
for j,(i,name,option,one,total,qty,tag,note) in enumerate(rows,1):
 sel,id,style,count,price,ship=d['latestRows'][i];sku=d['cartSkusB'][i][1];assert sel=='1' and sku and d['cartSkusB'][i][0].endswith(id+'.html')
 link='https://www.aliexpress.com/item/'+id+'.html?sku_id='+sku
 which,coords=('A',d['cartOffsetA']) if i>=7 else ('B',d['offsetsB'])
 x,y,w,h=coords[i][1:5]
 assert 77<y<910
 pic=out/'Screenshots'/f'{j:02d} {name}.jpg'
 if not pic.exists():subprocess.run(['magick',f'cart{which}.jpg','-crop',f'{w+6}x{h+9}+{x-6}+{y-10}','+repage','-quality','98',str(pic)],check=True)
 items.append(dict(num=j,name=name,option=option,trial=one,need=total,pack=qty,cart=int(count),price=money(price),ship=money(ship),tag=tag,note=note,original=style,link=link,sku=sku,pic=pic))
if __name__=='__main__':
 for p in items:print(p['name'],p['original'],p['sku'])
 print('totals',sum(p['price']*p['cart']for p in items),sum(p['ship'] for p in items))
