from film import *
def font(n,b=False):return ImageFont.truetype('/usr/share/fonts/noto/NotoSans-'+('Bold' if b else 'Regular')+'.ttf',n)
ft=font(22,True);fs=font(16);fb=font(17,True);small=font(14,True)
b=out/'Y-frame cable motion.mp4'
fps=24
enc=subprocess.Popen(['ffmpeg','-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1200x780','-r',str(fps),'-i','-','-c:v','libx264','-threads','4','-crf','17','-preset','veryfast','-pix_fmt','yuv420p','-movflags','+faststart',str(b)],stdin=subprocess.PIPE)
def desc(im,k,t,h,l,heading,sub,idx):
 draw=ImageDraw.Draw(im);dark='#12313c';accent='#00766a'
 draw.rounded_rectangle((22,20,370,92),10,fill='white')
 draw.text((38,30),'R2  250     /     Y-FRAME     •     0%d   /   04'%idx,fill=accent,font=small)
 draw.text((37,51),heading,fill=dark,font=ft)
 dz=pos(t,h,l)['z2'][1][2]
 draw.rounded_rectangle((922,20,1178,110),10,fill='white')
 for j,(label,num)in enumerate([('Tilt / heading',f'{t:.0f}°  /  {h:.0f}°'),('Rear travel',f'{dz:+.1f} mm'),('Loop top',f'{dz*.5:+.1f} mm')]):
  draw.text((937,30+j*25),label,fill=dark,font=fs);draw.text((1160,30+j*25),num,fill=accent,font=fb,anchor='ra')
 draw.rectangle((0,H-51,W,H),fill=dark);draw.text((26,H-38),sub,fill='white',font=fb)
 draw.text((W-25,H-38),'FIT STUDY   /   CAD',fill='#87dfd1',font=small,anchor='ra')
 return im
for i,(k,n,title,sub) in enumerate([
 ('Overview',5,'Bed and electronics','The plate tilts on three supports. The electronics bay and return tray stay fixed.'),
 ('Rear',7,'Rear cable loop','The teal sleeve bends at the bed. Its upper return moves half as far as the rear saddle.'),
 ('Saddle',5,'Rear mounting gap','The gold saddle fills the 5 mm gap. The two red screws still miss the printed fork.'),
 ('Bay',3,'Electronics bay','The five bed leads continue into the bay. Other wiring is shown for context.')]):
 focus(k);print(k,flush=True)
 for j in range(n*fps):
  x=j/(n*fps-1)
  if i==0:t,h,l=20,5+360*x,0
  if i==1:t,h,l=20+4*np.sin(np.pi*x)**2,5+360*x,0
  if i==2:t,h,l=20,5+360*x,0
  if i==3:t,h,l=20,5,0
  if i!=3 or j==0:im=desc(frame(t,h,l,k),k,t,h,l,title,sub,i+1)
  if j==0 or j==n*fps//4:
   im.save(k+str(j)+'.png');q=im.copy();q.thumbnail((520,338));q.save('anim'+k+str(j)+'.jpg')
  enc.stdin.write(im.tobytes())
enc.stdin.close();assert enc.wait()==0;win.Finalize()
