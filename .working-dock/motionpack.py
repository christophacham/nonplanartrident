from pathlib import Path
from PIL import Image,ImageFont,ImageDraw
import subprocess,numpy as np,json,base64,io
dest=Path('../outputs/R2 250/Cutter dock')
fp='/usr/share/fonts/TTF/OpenSans-'
def font(size,name='SemiBold'):return ImageFont.truetype(fp+name+'.ttf',size)
def web(im,w,q):
 t=io.BytesIO();im.thumbnail((w,1200),Image.Resampling.LANCZOS);im.save(t,'WEBP',method=5,quality=q)
 return 'data:image/webp;base64,'+base64.b64encode(t.getvalue()).decode('ascii')
tr=Image.open('trident.png')
data={'full':web(tr.copy(),544,86),'frames':[web(Image.open('frames/%02d.png'%j),646,75) for j in range(49)]}
Path('gfx.json').write_text(json.dumps(data,separators=(',',':')))
print('bytes',Path('gfx.json').stat().st_size,flush=True)
dark='#182937';muted='#526272';bg='#f5f8fa'
def overview():
 im=Image.new('RGB',(1840,1118),bg);d=ImageDraw.Draw(im)
 d.text((45,32),'TRIDENT R2 250     /     DOWNDRAFT CPAP',font=font(23),fill=muted)
 d.text((43,70),'Passive filament cutter',font=font(47),fill=dark)
 d.text((1798,88),'Front-left upright    /    First contact',font=font(27),anchor='ra',fill=dark)
 im.paste(tr.resize((654,850),Image.Resampling.LANCZOS),(42,159))
 im.paste(Image.open('profile.png').resize((1084,850),Image.Resampling.LANCZOS),(712,159))
 for r,c in [(45,dark),(41,'#ffc459')]:d.ellipse((148-r,437-r,148+r,437+r),outline=c,width=4)
 d.text((44,1036),'Fixed above the left idler',font=font(28),fill=dark)
 for x,color,l in [(717,'#279d90','Fixed pad'),(978,'#f28b23','Split shoe'),(1254,'#da2236','Crossbow lever'),(1595,'#334352','CPAP side')]:
  d.ellipse((x,1046,x+19,1065),fill=color)
  d.text((x+30,1036),l,font=font(27),fill=dark)
 im.save(dest/'Front left cutter.png')
 im.thumbnail((920,575));im.save('check.png')
overview()
encoder=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1600x900','-r','24','-i','-','-an','-c:v','libx264','-preset','fast','-crf','16','-movflags','+faststart','-pix_fmt','yuv420p',str(dest/'Passive cutter cycle.mp4')],stdin=subprocess.PIPE)
base=Image.new('RGB',(1600,900),bg);d=ImageDraw.Draw(base)
d.text((36,26),'Trident R2 250    /    Passive filament cutter',font=font(36),fill=dark)
d.text((1560,41),'CAD motion study',font=font(23),anchor='ra',fill=muted)
base.paste(tr.resize((510,663),Image.Resampling.LANCZOS),(36,103))
for r,c in [(36,dark),(33,'#ffca67')]:d.ellipse((119-r,320-r,119+r,320+r),outline=c,width=3)
d.text((36,789),'Front-left upright',font=font(29),fill=dark)
d.text((36,833),'Above the belt idler',font=font(22,'Regular'),fill=muted)
def phase(start,end,frames,label):
 for k in np.rint(np.linspace(start,end,frames)).astype(int):
  im=base.copy();d=ImageDraw.Draw(im)
  im.paste(Image.open('frames/%02d.png'%k).resize((984,663),Image.Resampling.LANCZOS),(579,103))
  d.text((579,789),label,font=font(29),fill=dark)
  d.text((579,833),'Orange shoe on lever     /     Green pad on frame',font=font(22,'Regular'),fill=muted)
  d.text((1559,795),f'{max(0,k-22)*19/26:.1f}°',anchor='ra',font=font(26),fill=dark)
  encoder.stdin.write(im.tobytes())
for p in [(0,0,19,'Approach'),(0,14,28,'Slide left in front of the stop'),(14,22,20,'Move toward the rear'),(22,22,22,'First contact'),(22,48,48,'Press the lever forward'),(48,48,24,'Illustrative stroke limit'),(48,22,35,'Release the lever'),(22,14,17,'Clear the stop'),(14,0,29,'Exit to the right'),(0,0,12,'Clear of the dock')]: phase(*p)
encoder.stdin.close();assert not encoder.wait()
