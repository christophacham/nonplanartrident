from render import *
from functools import lru_cache
@lru_cache(None)
def f(n,wt='SemiBold'):return ImageFont.truetype('/usr/share/fonts/TTF/OpenSans-'+wt+'.ttf',n)
ink='#142D3B';sub='#4A6573';aqua='#007F7B';red='#C62735';paper='#FBFCFC'
w=1264;h=992;wid=w+496
@lru_cache(None)
def tab():
 v=np.load('usable3.npz')
 return v['xy'],v['x'],np.loadtxt('usable3.csv',skiprows=1,delimiter=',')
def page(i):
 xy,x,d=tab();l=xy[i];v=d[i]
 start=(10.0,10.0)
 shot=show(l,x[i],target=(-152,231,-75),height=583)
 im=Image.new('RGB',(wid,h),paper);im.paste(shot,(0,0))
 draw=ImageDraw.Draw(im)
 def write(x,y,s,size=20,c=ink,weight='SemiBold',align='la'):
  draw.text((w+x,y),s,font=f(size,weight),fill=c,anchor=align)
 def line(y):draw.line((w+35,y,w+461,y),fill='#D8E1E5',width=2)
 write(35,24,'TRIDENT R2    /    V32',18,aqua,'Bold')
 write(35,58,'Toolhead travel',38)
 write(35,117,'X  %3.0f    Y  %3.0f mm'%tuple(l),26)
 # map
 x0=w+87;y0=172;b=320;scale=b/250
 draw.rounded_rectangle((x0,y0,x0+b,y0+b),radius=5,fill='#EDF2F4',outline='#8399A4',width=2)
 for j in range(1,5):
  draw.line((x0,y0+j*64,x0+b,y0+j*64),fill='#D4DFE4',width=1);draw.line((x0+j*64,y0,x0+j*64,y0+b),fill='#D4DFE4',width=1)
 draw.rectangle((x0,y0+b-25*scale,x0+16*scale,y0+b),fill='#E49692')
 def pos(u):return (x0+scale*u[0],y0+b-scale*u[1])
 if i>0:draw.line([pos(u)for u in xy[:i+1]],width=3,fill='#008D86')
 px,py=pos(l);draw.ellipse((px-10,py-10,px+10,py+10),fill=red,outline=paper,width=2)
 write(64,174,'250',16,sub,'Regular','rm');write(64,489,'0',16,sub,'Regular','rm')
 write(88,506,'FRONT',15,sub);write(407,506,'250',16,sub,'Regular','ra')
 write(36,542,'Shaded corner reserved for the cutter',18,sub,'Regular')
 line(585);write(35,603,'MOVING LENGTHS',16,sub,'Bold')
 for j,(t,c,mm)in enumerate([('CPAP hose','#B9B8AF',L0[0]),('SHT36 cable','#202B37',L0[1]),('PTFE tube','#00AAA5',L0[2]+15.3)]):
  y=648+42*j;draw.ellipse((w+37,y-7,w+51,y+7),fill=c)
  write(66,y,t,21,ink,'SemiBold','lm');write(459,y,'%.1f mm'%mm,21,ink,'SemiBold','rm')
 line(764)
 write(35,779,'SLIDE THROUGH CLIPS',16,sub,'Bold')
 for j,(name,idx)in enumerate([('Black cable · saddle 3',19),('PTFE · guide 1',21)]):
  y=826+39*j;write(35,y,name,20,sub,'Regular','lm');write(459,y,'%+.1f mm'%(v[idx]-d[0,idx]),21,aqua,'SemiBold','rm')
 line(893)
 write(35,914,'One fitted path  ·  5 mm steps or less',18,sub)
 write(35,944,'Other approaches can snag near the rear.',18,'#A12E32')
 return im
if __name__=='__main__':
 setupgl(w,h,1.45);t=time.time()
 if len(sys.argv)<2:
  for i in [0,35,88,136,186]:
   im=page(i);im.thumbnail((1100,664));im.save('p%d.png'%i)
 else:
  a=tab()[0];out=subprocess.Popen(['ffmpeg','-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{wid}x{h}','-r','24','-i','-','-c:v','libx264','-pix_fmt','yuv420p','-crf','17','-threads','2','-preset','veryfast','-movflags','+faststart','-an','Reach.mp4'],stdin=subprocess.PIPE)
  for i in range(len(a)):
   v=page(i).tobytes()
   hold={0:27,35:11,82:7,91:7,136:15,186:13,236:7,307:11,352:6,422:10,459:21}.get(i,0)
   for j in range(hold+1):out.stdin.write(v)
   if i%50==0:print(i,time.time()-t,flush=True)
  out.stdin.close();assert out.wait()==0
