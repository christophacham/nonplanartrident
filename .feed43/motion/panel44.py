from isolate import *
import subprocess
from math import sqrt
o=Path(os.environ['R2'])/'Rear left flat bed';o.mkdir(exist_ok=True)
ink='#102D3B';muted='#466472';teal='#007B73';red='#B63438'
def write(d,x,y,t,sz=25,col=ink,weight='SemiBold',anchor='la'):
 d.text((x,y),t,font=font(sz,weight),fill=col,anchor=anchor)
def plate():
 setview(1100,1000,1.75);switch('open')
 left=shot([.14,-.88,.61],[-276,277,-117],287);left.save(o/'Flat bed and loop.png')
 switch('all')
 full=shot([.55,-.93,1.17],[-148,218,-117],552);full.save(o/'Installed view.png')
 switch('bare')
 close=shot([-.70,-.60,.21],[-320,280.8,-209.42],32);close.save(o/'Tip and edge.png')
 side=shot([-.98,.10,0],[-320,280.8,-209.42438],26)
 d=ImageDraw.Draw(side)
 mid=500;dh=1000/26*7.951166/2
 a=round(mid-dh);b=round(mid+dh)
 d.line((611,a,910,a),fill=teal,width=4);d.line((611,b,910,b),fill=teal,width=4)
 d.line((815,a,815,b),fill=teal,width=4)
 for y,sign in [(a,1),(b,-1)]:d.polygon([(815,y),(803,y+26*sign),(827,y+26*sign)],teal)
 d.rounded_rectangle((649,449,980,548),radius=13,fill='#F3FAFA',outline=teal,width=3)
 write(d,815,497,'7.95 mm',55,teal,'Bold','mm')
 side.save(o/'Nozzle gap.png')
 im=Image.new('RGB',(1880,1260),'#F8FAFB');d=ImageDraw.Draw(im)
 write(d,40,20,'TRIDENT R2    /    250 mm     •     FLAT BED',22,teal,'Bold')
 write(d,40,61,'Rear-left print corner',49)
 write(d,1840,75,'X 0    Y 250 mm      /      Tilt 0°',30,muted,'SemiBold','ra')
 im.paste(left,(40,149))
 im.paste(side.crop((0,160,1100,840)).resize((674,417),Image.Resampling.LANCZOS),(1165,149))
 write(d,1165,588,'At maximum modeled lift',32)
 write(d,1165,643,'The nozzle is directly over the print corner.',25,muted,'Regular')
 write(d,1165,680,'The level sheet still sits 7.95 mm below it.',25,muted,'Regular')
 d.line((1165,750,1840,750),fill='#CCDAE0',width=2)
 write(d,1165,781,'View from above',29)
 # exact local top outline at the 4 mm radius and 2 mm nominal margin
 x0=1190;y0=860;scale=31
 pts=[(x0+4*scale,y0),(x0+9*scale,y0),(x0+9*scale,y0+8.3*scale),(x0,y0+8.3*scale)]
 pts += [(x0+scale*(4-4*np.cos(t)),y0+scale*(4-4*np.sin(t)))for t in np.linspace(0,np.pi/2,80)]
 d.polygon(pts,fill='#B8C9D4')
 x=x0+2*scale;y=y0+2*scale
 d.rectangle((x,y,x0+9*scale,y0+8.3*scale),fill='#196D71')
 d.ellipse((x-12,y-12,x+12,y+12),fill='#E13540',outline='white',width=3)
 d.line((x+11,y,x0+9*scale+15,y),fill=red,width=3)
 write(d,1512,900,'Nozzle axis',24,red)
 write(d,1512,958,'2 mm from the left',22,muted,'Regular')
 write(d,1512,992,'and rear edge lines.',22,muted,'Regular')
 write(d,1512,1044,'1.17 mm to the',22,ink)
 write(d,1512,1078,'rounded sheet edge.',22,ink)
 write(d,40,1185,'Upper frame hidden for visibility. The hose, cable and PTFE retain their installed lengths.',25,muted,'Regular')
 im.save(o/'Corner check.png');im.thumbnail((1070,760));im.save('corner/panel.png')
def film():
 setview(1350,1040,1.25)
 proc=subprocess.Popen(['ffmpeg','-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1840x1040','-r','24','-i','-','-c:v','libx264','-pix_fmt','yuv420p','-crf','17','-threads','3','-preset','veryfast','-movflags','+faststart','-an',str(o/'Flat bed corner.mp4')],stdin=subprocess.PIPE)
 for t,name,ix in [(0,'From the front',0),(1,'From the right',2)]:
  v=datas[t];rec=np.loadtxt('corner/sweep%d.csv'%ix,delimiter=',',skiprows=1)
  poses=list(range(0,len(rec)-2,1 if t==0 else 2))
  for j,i in enumerate(poses):
   # stay on the 250 square
   loc=rec[i,:2];shotwide=t==1
   switch('open')
   pic=shot([.1,-.75,.66],[-200 if shotwide else -264,274 if shotwide else 237,-136 if shotwide else -131],364 if shotwide else 336,t,i)
   img=Image.new('RGB',(1840,1040),'#FBFCFC');img.paste(pic,(0,0));d=ImageDraw.Draw(img)
   def label(x,y,st,size=21,color=ink,w='SemiBold',a='la'):write(d,1350+x,y,st,size,color,w,a)
   label(29,30,'TRIDENT R2   /   FLAT BED',19,teal,'Bold')
   label(29,70,name,38)
   label(29,142,'X %g    Y %g mm'%(round(loc[0],2),round(loc[1],2)),25)
   a,b,L=1425,218,334
   def point(x,y):return a+L*x/250,b+L-L*y/250
   d.rectangle((a,b,a+L,b+L),fill='#ECF2F5',outline='#889CA5',width=2)
   for u in range(50,250,50):
    d.line((point(u,0),point(u,250)),fill='#C4D3D9');d.line((point(0,u),point(250,u)),fill='#C4D3D9')
   label(76,183,'REAR',16,muted)
   label(76,566,'FRONT',16,muted)
   if j>0:d.line([point(*r) for r in rec[:i+1,:2]],fill=teal,width=5)
   x,y=point(*loc);d.ellipse((x-12,y-12,x+12,y+12),fill=red,outline='white',width=3)
   label(29,625,'NEAREST PTFE TO FRAME',17,muted,'Bold')
   label(29,660,'%.2f mm'%rec[i,31],36,red if rec[i,31]<.35 else teal)
   label(29,746,'NOZZLE ABOVE SHEET',17,muted,'Bold')
   label(29,781,'7.95 mm',36,ink);label(29,852,'0° tilt   /   +65 mm lift',23,muted)
   label(29,949,'Modeled travel with the upper',20,muted,'Regular');label(29,979,'frame hidden for visibility.',20,muted,'Regular')
   frames=img.tobytes()
   for z in range(1+(13 if j==0 else 43 if j==len(poses)-1 else 0)):proc.stdin.write(frames)
 proc.stdin.close();assert proc.wait()==0
if __name__=='__main__':
 plate();film()
