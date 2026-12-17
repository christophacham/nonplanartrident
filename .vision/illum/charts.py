import numpy as np,csv
from PIL import Image,ImageDraw,ImageFont
from pathlib import Path
out=Path('../outputs/R2 250/Lighting layout study')
def label(x,y,s,z=25,c='#143144',b=False,a='la'):
 ft=ImageFont.truetype('/usr/share/fonts/TTF/OpenSans-'+('Bold' if b else 'SemiBold')+'.ttf',z)
 d.text((x,y),s,fill=c,font=ft,anchor=a)
def stat(a):return round(a.mean()*100,3)if len(a) else ''
rows=[]
for k in ['cpap','4010']:
 for sc,title in enumerate(['Plate at layer one','Block 120x120x100','Tip patch','Front up 12 degrees','Rear up 12 degrees']):
  dat=np.load(f'illum/h{sc}{k}.npz');v=dat['stats'];valid=dat['mask'];ring=dat['ring']
  for ix,labs in [(3,'Upper'),(5,'Upper + low'),(7,'All frame')]:
   ct=(v[:,:ix]>1e-5).sum(1)
   if sc==2:subjects=[('On bed',valid)]
   else:subjects=[('All',np.ones_like(ct,bool))]+[(a,valid[:,j,:])for j,a in enumerate(['C','E','F','73'])]
   for lab,mask in subjects:
    if not mask.any():continue
    z=ct[mask];rr=''
    if sc==2:rr=stat((ct+(ring[None,:]>0))[mask]>=2)
    rows.append([k.upper(),title,labs,lab,len(z),stat(z>0),stat(z>=2),rr])
with open(out/'Direct paths.csv','w')as f:
 w=csv.writer(f);w.writerow(['Head','Target','Groups','Filter','Point and pose pairs','One or more frame bars %','Two or more frame bars %','Two or more sources incl lens ring as one %']);w.writerows(rows)
dt=np.load('illum/h2cpap.npz');vv=dt['stats'];inc=dt['mask'];r=dt['ring']
print('sample counts',inc.sum(),(r>0).sum(),(inc&(r>0)).sum(),len(r))
im=Image.new('RGB',(1800,1120),'#f4f7f7');d=ImageDraw.Draw(im)
label(44,18,'Where the head casts a shadow',48,b=True)
label(46,93,'CPAP    /    First layer    /    10 × 10 mm patch around the nozzle    /    Rear of the bed at the top',26,'#466273')
cols=['#912c3c','#e29333','#9fd5ca','#258d83','#116462']
for ii,(lab,c) in enumerate([('No direct path',cols[0]),('One source',cols[1]),('Two sources',cols[2]),('Three or more',cols[3]),('Nozzle', '#193245')]):
 x=48+345*ii;d.rounded_rectangle((x,164,x+33,197),6,fill=c);label(x+48,160,lab,25)
poses=np.array([(x,y) for y in (0,25,75,125,175,225,250) for x in (0,25,75,125,175,225,250) if x>=16 or y>=25])
# One physical pose in all three panels.
j=np.flatnonzero(np.all(poses==[225,75],axis=1))[0]
for i,(num,rr)in enumerate([(3,False),(5,False),(5,True)]):
 vv0=(vv[:,:num]>1e-5).sum(1)
 if rr:vv0+=(r>0)[None,:]
 x=53+580*i;y=306
 label(x+259,229,['Upper lights only','Add both low sides','Add the nozzle ring'][i],32,b=True,a='ma')
 z=np.insert(vv0[j],60,-1).reshape(11,11).T[::-1]
 for u in range(11):
  for t in range(11):
   c=z[t,u];xx=x+47*u;yy=y+47*t
   d.rounded_rectangle((xx,yy,xx+43,yy+43),radius=5,fill=cols[min(c,3)]if c>=0 else '#193245')
   if c<0:d.ellipse([xx+12,yy+12,xx+31,yy+31],outline='white',width=3)
 label(x+259,845,f'{100*(vv0[inc]>=2).mean():.1f}%',48,'#0b7169',True,'ma')
 label(x+259,919,'with at least two light paths',25,a='ma')
d.line((46,984,1752,984),fill='#b8cbd1',width=2)
label(46,1002,'The grids show X225 Y75. Percentages include all 48 poses and omit points outside the plate and directly under the tip.',23)
label(46,1047,'Each diffuser counts once. The six lens LEDs count as one source. Direct paths do not measure brightness or glare.',23,'#446273')
im.save(out/'Nozzle shadows.png');im.thumbnail((1070,800));im.save('illum/shadows.png')
