from show74 import *
def paper(w,h):
 im=Image.new('RGB',(w,h),'#f7f8f7')
 return im,ImageDraw.Draw(im)
def txt(d,x,y,s,size=25,heavy=False,c=None,an='la'):
 d.text((x,y),s,font=ImageFont.truetype('/usr/share/fonts/TTF/OpenSans-'+('Bold'if heavy else'SemiBold')+'.ttf',size),fill=c or ('#162e40'if heavy else '#415769'),anchor=an)
def save(im,n,f):
 im.save(out/(n+'.jpg'),quality=97,subsampling=0)
 im.thumbnail((1150,960));im.save(f+'.jpg',quality=94)
def partview(m,off,T,L,w,h,s=1.25):
 q,uv=show(m,np.array(off)+T,np.array(T),L,int(w*s),int(h*s),9)
 return q.resize((w,h),Image.Resampling.LANCZOS)
im,d=paper(2100,1480)
txt(d,43,25,'DownDraft    /    Nozzle camera',50,True)
txt(d,2052,45,'74     •     EZON OV9734     /     5 mm',26,True,'#177677','ra')
txt(d,43,112,'01    Front clamp     /     CPAP',34,True)
txt(d,1069,112,'02    Looking up past the tip     /     Dual 4010',34,True)
im.paste(partview(installed(),[25,-154,-66],[0,-15,14],72,988,720),(44,171))
im.paste(partview(installed('D'),[30,93,-148],[0,-15,12.5],49,988,720),(1068,171))
txt(d,45,904,'Two M2 screws clamp the lower lip. The outer holes keep the M3 heads accessible.',22)
txt(d,1068,904,'The six white LEDs surround the lens. The same carrier fits both heads.',22)
txt(d,42,980,'03    Retention and wiring',31,True)
im.paste(partview(assembly,[80,49,139],[1,-22,17],58,800,383),(44,1040))
im.paste(partview({k:m for k,m in assembly.items()if k.startswith(('EZON','Lead','Flex'))},[-70,38,57],[3,-20,15],33,638,383),(867,1040))
txt(d,1540,1047,'Right-side lead exit',27,True)
for i,txt1 in enumerate(['Lace the jacket through the slot.','The enlarged view shows the','short breakout at the solder pads.','','Lens centre above the tip     10.5 mm','Forward offset                        16 mm','Aim down                                    33.3°','Focus target                             19.1 mm']):
 txt(d,1540,1100+i*39,txt1,23)
save(im,'Mounted camera','mount74')
