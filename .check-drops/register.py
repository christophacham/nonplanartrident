from calcs import *
target=src.parent/'Cable drop review'
target.mkdir(exist_ok=True)
q0={'L':(2,-373.2,256,6,'Step rearward past the duct foot. Turn inward above the 6020 exhaust. Confirm physical exit.'),
'R':(1,-28.5,105,6,'Relocate origin from rear to front of right blower. Use the gap between BLDC ribs. Confirm physical exit.'),
'E':(1,-69,366,8,'Share a passage with the other Eco pair. Turn right under deck first to miss A32.'),
'U':(1,-146,366,8,'Shift right around rear Z cover and M5 screw. Keep moving loop. Verify real bend limit.')}
with open(target/'Main routing review.csv','w',encoding='utf-8-sig',newline='')as f:
 w=csv.writer(f)
 w.writerow(['Wire ID','From','To','Scope','Reference X mm','Reference Y mm','Reference Z mm','At deck X mm','At deck Y mm','Plan offset mm','Along wire to deck mm','End X mm','End Y mm','End Z mm','Review panel','Proposed passage centre X mm','Proposed passage centre Y mm','Bare bore concept mm','Notes'])
 for k in ids:
  first=np.array(R[k][0][:3]);end=np.array(R[k][-1][:3]);deck=['']*4
  changes=['']*4
  if k in cross:
   path=crossing(k,-500)
   deck=[*path[-1,:2],np.linalg.norm(path[-1,:2]-first[:2]),np.linalg.norm(np.diff(path,axis=0),axis=1).sum()]
   deck=np.round(deck,2)
   if k.startswith('M'):
    scope='Corner return';note='Use existing rear '+('left 04' if k[1]=='0' else 'right 01')+' notch. The motor requires side entry. Keep upright support.'
   else:
    scope='Proposed local pass-through'
    item=q0['U' if k.startswith('K') else k[0]]
    changes=item[:4];note=item[4]
  elif k in ('MZ1','MZ2','A32','A33','A34','B01','B02'):
   scope='Bed via 20';note='Existing sleeve in 04. The tab 65 reference is downstream of the opening. Keep the flexible return.'
  elif first[2]<-500:
   scope='Within bay';note='No chamber crossing.'
  else:scope='Local to toolhead';note='No separate deck penetration.'
  row=net[k]
  w.writerow([k,row['From Ref']+'.'+row['From Pin'],row['To Ref']+'.'+row['To Pin'],scope,*first.round(2),*deck,*end.round(2),*changes,note])
