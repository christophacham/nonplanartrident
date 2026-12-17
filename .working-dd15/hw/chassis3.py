from graphics3 import *
gr=defaultdict(list)
main='283844';shell='344754';light='8194a3';silver='adbcc9';black='1d2830';accent='fc5e34';green='26887f';gold='dc9e50'
def load(tag):return pickle.load(open(tag+'.pkl','rb'))
def add(m,group,color,limit):
 m=mesh(m,limit)
 m.vertices=np.stack((m.vertices[:,0]+195,m.vertices[:,2]+300,195-m.vertices[:,1]),axis=1)
 gr[group,color].append(m)
for tag in ['20','40','41','50','51','52','56','cf']:
 for i,name,col,b,m in load(tag):
  gp='static';limit=900;cc=main
  if tag=='20':
   gp='bed' if i<16 else 'lift'+str((i-16)//31)
   cc={'21486b':green,'119d95':accent,'889bae':'4a656b','c8d3d7':silver,'ce8134':gold,'6b4222':'6b4222','d59234':gold,'434b51':black}.get(col,light)
   limit=5800 if 'holder' in name else 650
  if tag=='40':
   cc='244951' if i%2==0 else black
   gp='cooling';limit=8200
  if tag=='41':
   if i not in (12,15,16,22):continue
   cc=accent if i in (15,16) else black;limit=2700
  if tag=='50':limit=3500;cc=black
  if tag=='51':
   if i==0:continue
   limit=9900;cc=main
  if tag=='52':
   if i not in [12,14,47]:continue
   cc=black if i==47 else light;limit=3800
  if tag=='cf':
   limit=16000 if i==1 else 3500
   cc=accent if 'pad' in name else main
  add(m,gp,cc,limit)
for i,name,col,b,m in load('10'):
 ext=b[3:]-b[:3]
 size=ext.max()
 if '16 R2 spool' in name:continue
 if i in (576,577,578,579,584,585,586,587,588,617):continue
 if "T-Nuts" in name:continue
 if size<10 and (col!='f00000' and size<8 or not b[2]>-201):continue
 if '14 R2 feet' in name and b[4]<45 and b[2]<-510:continue
 cc={'f00000':accent,'191919':main,'a0a0a0':light,'cbcbcb':silver,'f3cb7c':gold,'63666a':black}.get(col,black)
 if size>200 and sorted(ext)[-2]<25:
  cc='344452' if sorted(ext)[-2]>18 else silver
 if '15 R2 rear' in name and size>200:cc='101b21'
 if '12 R2 frame' in name and size>240:cc='374853'
 if '_Belt' in name:cc='986036'
 if 'motor' in name.lower() and max(ext[:2])>38:cc=main
 if '13 R2 Z' in name and size>240 and max(ext[:2])<10:cc=silver
 if '14 R2 feet' in name and b[2]<-588:cc=accent
 limit=95 if size<=16 else 250 if size<=36 else 1100 if size<=110 else 2500
 add(m,'static',cc,limit)
export('trident',gr)
