from layout import *
def revised():
 make()
 corr=json.loads(Path('adjust.json').read_text())
 for k,o in R.items():
  pts=corr.get(k,o['path'].tolist())
  if k=='K01':
   pts=pts[:-1]+[[-49,337,-540],[-49,323,-540]]
  if k.startswith('K') and k!='K01':
   xx,h={'K02':(-48,-539),'K03':(-50,-539),'K04':(-50.4,-541.45),'K05':(-47.6,-541.45)}[k]
   pts[0]=[xx,323,h];pts.insert(1,[xx,318,h])
  if k=='K05':pts[-1]=[-190,306,-563]
  if k=='M03':
   pts=pts[:1]+[[-373.4,390.1,-497.9],[-373.4,383.65,-497.9]]+pts[8:]
  if k in ['A33','A34']:
   if k=='A33':pts=pts[:1]+[[-217.6,354,-554],[-217.6,344,-554],[-219,342,-567]]+pts[-2:]
   else:pts=pts[:1]+[[-217.6,357,-548],[-217.6,368,-548]]+pts[-3:]
  if k=='M04':
   pts=pts[:1]+[[-165.5,364,-493],[-120,366,-493]]+pts[-2:]
  if k=='A02':pts[-1]=[-235.5,332,-570]
  if k in ['F10','F11','F12']:pts[0][1]=251.
  if k in ['K01','S01','F01','F02']:pts.insert(1,[pts[0][0],pts[0][1],-534.5])
  if k=='M04':o['group']='Toolhead'
  if k=='M03':o['group']='Control'
  seg,sm,rad=rounded(pts,o['bend'] if k!='M04' else 6.5)
  o.update(path=vec(pts),segments=seg,points=sm,radius=rad,length=np.linalg.norm(np.diff(sm,axis=0),axis=1).sum())
  if rad<o['diameter']*.64:print('low radius',k,rad,flush=True)
 return R,T
if __name__=='__main__':
 from scene import audit
 revised();pack();print('count',len(R),'ties',len(T));print(pairs(.06));audit('revcheck.txt')
