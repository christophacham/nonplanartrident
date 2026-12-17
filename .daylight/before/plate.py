from PIL import Image,ImageFont,ImageDraw
from pathlib import Path
import numpy as np, json,csv
out=Path('../outputs/R2 250/Daylight')
navy='#122838';sub='#476274';gold='#ffb61a';green='#00c8bb';bg='#f3f6f7'
def tx(x,y,t,size=26,color=navy,b=True):
 d.text((x,y),t,font=ImageFont.truetype('/usr/share/fonts/TTF/OpenSans-'+('Bold' if b else 'SemiBold')+'.ttf',size),fill=color,anchor='lt')
def arrow(x,y,u,v,col):
 a=np.array([u-x,v-y],float);a/=np.linalg.norm(a);q=a[::-1]*[-1,1];p=np.array([u,v])
 d.line((x,y,u,v),col,6);d.polygon([tuple(p),tuple(p-22*a+10*q),tuple(p-22*a-10*q)],col)
def pic(name,x,y): im.paste(Image.open(name+'.png').resize((864,720),Image.Resampling.LANCZOS),(x,y))
im=Image.new('RGB',(1800,1230),bg);d=ImageDraw.Draw(im)
tx(36,30,'TRIDENT R2   /   250                                      DAYLIGHT     •     01     /     FIT STUDY',22,sub)
tx(36,80,'Two side lights with an optional front fill',50)
pic('primary',28,162);pic('under',908,162)
tx(54,188,'FRONT LEFT',22);tx(930,188,'LOOKING UP FROM THE RIGHT',22)
for x,title,desc,extra,col,ang,sign in [(40,'Left   /   270 mm','24 mm outboard of rail centre','Shift 38 mm toward the front',gold,35,1),(628,'Right   /   270 mm','Directly below the spool rail','Shift 30 mm toward the front',gold,35,-1),(1216,'Front   /   270 mm','10 mm forward of rail centre','Aim toward the back of the bed',green,42,1)]:
 d.rounded_rectangle((x,911,x+540,921),5,fill=col)
 tx(x,947,title,31);tx(x,1002,desc,24,sub,False);tx(x,1041,extra,24,sub,False)
 o=x+57;d.line((o-55,1100,o+55,1100),'#9bb0b9',2);arrow(o,1100,o+sign*54,1100+54*np.tan(np.deg2rad(ang)),navy)
 tx(x+132,1100,f'{ang}° down from horizontal',24)
tx(40,1180,'Colour identifies position. All bars emit white light. Brackets and moving harness omitted for clarity.',22,sub,False)
im.save(out/'Placement.jpg',quality=96)
im=Image.new('RGB',(1800,1030),bg);d=ImageDraw.Draw(im)
tx(36,34,'TRIDENT R2   /   250                                      DAYLIGHT     •     02     /     ALTERNATIVES',22,sub)
tx(36,86,'Beyond the upper rails',48)
pic('other',30,185)
for i,(col,title,detail,desc) in enumerate([(gold,'Raised bridge   /   370 mm','130 mm above frame top  ·  straight down','Separate arch. Leave room for the hose loop.'),(green,'Low side bars   /   270 or 370 mm','34 mm outboard  ·  10° down and inward','Good for texture. The side ducts cast shadows.'),('#ed507b','Rear uprights   /   158 mm','32 mm outboard  ·  40° toward the front','Edge light only. Shield the front cameras.'),(gold,'Front sill   /   270 mm','21 mm above lower rail  ·  40° upward','Service light. Little direct light on the build face.')]):
 y=198+i*182;d.rectangle((931,y,944,y+122),col);tx(970,y,title,31);tx(970,y+54,detail,25);tx(970,y+95,desc,24,sub,False)
tx(36,955,'Independent concepts shown together. Each requires a support. Check panel clearance, bed motion and camera reflections before fitting.',22,sub,False)
im.save(out/'Alternatives.jpg',quality=96)
import matplotlib.pyplot as plt
fig,axs=plt.subplots(2,3,figsize=(12,8),layout='constrained')
for row,z in enumerate([-205.65,-285]):
 arr=np.load('photo'+str(z)+'.npy')
 for j,(name,gg) in enumerate([('Front alone',[3]),('Offset side pair',[0,1]),('Sides + front fill',[0,1,2])]):
  ax=axs[row,j];m=arr[:,gg].sum(1).mean(0).reshape(26,26).T;p=ax.imshow(m,origin='lower',vmin=0,vmax=34,cmap='inferno',extent=[0,250,0,250]);ax.set_title(name+'   /   '+str(round(m.mean(),1)),weight='bold');ax.set_xlabel('Front edge   ·   X (mm)');ax.set_ylabel(('First layer' if row==0 else '79 mm lower')+'   ·   Y (mm)')
fig.colorbar(p,ax=axs,label='Relative direct light   /   common scale');fig.suptitle('Mean incident light across 25 head positions   ·   level bed',weight='bold',fontsize=16)
fig.savefig(out/'Coverage.png',dpi=150)
st=json.load(open('stations.json'))|json.load(open('options.json'))
with open(out/'Fit.csv','w')as fp:
 f=csv.writer(fp);f.writerow(['Station','Length','X','Y','Z','Axis X','Axis Y','Axis Z','Aim X','Aim Y','Aim Z','Degrees down or yaw','Fixed gap','Beam bound','4010 bound','CPAP bound','Hose samples'])
 for src in ['res','more']:
  for row in open(src).readlines()[2:]:
   fields=row.split();key=' '.join(fields[:-6]);c,a,n,t=st[key];f.writerow([key,fields[-6],*c,*a,*np.round(n,5),t,*fields[-5:]])
