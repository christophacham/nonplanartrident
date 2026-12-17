from verify77 import *
def groups(k):return read(k)[0]
def disp(k,exp=False,full=False):
 a=bodies(k,0,not exp or full)
 if exp:
  a={n:m for n,m in a.items() if not n.startswith(('Lead','Flex','NC76'))}
  for n,m in list(a.items()):
   d=read(k)[1].get(n,np.zeros(3))
   if k=='C':
    if n=='Bridge':d=16*U
    if n=='Liner':d=12*U
    if n.startswith('M2'):d=24*U
   if n.startswith('EZON'):d= -14*D if k!='C' else 7*U
   a[n]=m.copy().apply_translation(d)
 return a
def lightmesh(k,head):
 return {n:m for n,m in (fixed|(air if head=='CPAP' else fan)|bodies(k)).items() if m.bounds[0,2]<63}
def photo(m,o,t,wd,w,h,s=1.3,q=9):
 im,uv=show(m,np.array(t)+o,np.array(t),wd,int(w*s),int(h*s),q)
 return im.resize((w,h),Image.Resampling.LANCZOS),lambda v:uv(v)/s
def txt(d,x,y,s,size=24,c='#294556',bold=False,anc='la'):
 d.text((x,y),s,font=ImageFont.truetype('/usr/share/fonts/TTF/OpenSans-'+('Bold' if bold else 'SemiBold')+'.ttf',size),fill=c,anchor=anc)
ink='#122c3c';green='#00766e';paper='#f7f8f7'
def save(img,n,stamp):
 img.save(dst/(n+'.jpg'),quality=97,subsampling=0)
 img.thumbnail((1100,940));img.save(work/(stamp+'.jpg'),quality=94)
def sheet():
 im=Image.new('RGB',(2200,1660),paper);pen=ImageDraw.Draw(im)
 txt(pen,42,21,'Three ways to hold the nozzle camera',52,ink,True)
 txt(pen,2151,37,'DOWNDRAFT    /    DESIGN STUDY   77',25,green,True,'ra')
 txt(pen,44,101,'Each design uses one printed red cover, the existing mounting holes and the 5 mm EZON module. Hardware is shown with the cover off.',26)
 for i,k in enumerate('ABC'):
  x=42+i*714
  c=green if i==2 else ink
  pen.line([x,169,x+684,169],fill=c,width=5)
  txt(pen,x,185,k+'    '+['Pinch collar','Locking fork','Padded bridge'][i],35,c,True)
  txt(pen,x,244,['One M2 screw and a nut','One M2 screw, insert and flat fork','Two M2 screws, inserts, strip and pad'][i],25)
  angles=[[95,117,-8],[54,111,-15],[48,109,18]]
  for j in (0,1):
   o=angles[i] if not j else [[53,84,-32],[32,98,-25],[64,82,-1]][i]
   tc=([[0,-17,13],[0,-17,12.5],[0,-17,13]][i] if not j else [[0,-14,10],[-3,-12,10],[0,-10,22]][i])
   width=([27,26,30][i] if not j else [48,48,51][i])
   m=disp(k,j)
   a,uv=photo(m,o,tc,width,685,492,1.25,10)
   im.paste(a,(x,301+j*508))
   label=['FITTED','EXPLODED'][j]
   pen.rounded_rectangle((x+14,315+j*508,x+154,351+j*508),radius=6,fill='#f7faf9')
   txt(pen,x+84,332+j*508,label,18,c,True,'mm')
  txt(pen,x,1335,['Fewest added parts','Positive pullout stop','First choice for a bench test'][i],28,c,True)
  lines=[['The screw closes the split barrel.','Friction holds the camera. The ducts','block a straight hex key.'],['The fork slips behind the collar.','It stops pullout but leaves some play.','The screw is reachable on both heads.'],['The saddle captures the collar. A soft','pad presses it into the seat. Remove','the cover to reach the two screws.']][i]
  for j,line in enumerate(lines):txt(pen,x,1392+j*42,line,25)
 pen.line([43,1541,2154,1541],fill='#b0bfc3',width=2)
 txt(pen,43,1572,'Concepts only     /     Cable omitted in exploded views     /     Confirm the real lens collar, camera focus and hot retention before running at speed.',25)
 save(im,'Compare mounts','compare')
if __name__=='__main__':sheet()
