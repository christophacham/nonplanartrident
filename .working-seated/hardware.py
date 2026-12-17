from article import *
def basis(axis):
 u=unit(np.cross(axis,[0,0,1] if abs(axis[2])<.8 else [1,0,0]))
 return u,np.cross(axis,u)
def tag(t,p,a,r,w=.60,L=2.45,group='Ties',color='#929CA6',desc='bundle wrap'):
 u,v=basis(a);c=ring(p,a,r,w,L)
 loop=[p+(r-w/2)*(u*np.cos(t)+v*np.sin(t)) for t in np.linspace(0,2*pi,33)]
 return (t+' '+desc,c,color,group),dict(id=t,group=group,label=desc,color=color,diameter=1.25,points=np.round(loop,3).tolist(),length=round((r-.3)*pi*2,2))
def roundedband(k,point,l,w,h,corner,thick=.87,axis='y',name='Deck bridge'):
 # A closed flat strap seated around the root with its head on the service side.
 x,y,z=point
 def solid(dx,dz,rad,wt):
  a=cq.Workplane('XY').box(dx,wt,dz).edges('|Y').fillet(rad).val()
  return a
 b=solid(w,h,corner,l).cut(solid(w-2*thick,h-2*thick,corner-thick,l+.5))
 head=cq.Workplane('XY').box(5,l+1.45,3.5).edges('|Y').fillet(.62).translate((0,0,-h*.5-1.55)).val()
 b=b.fuse(head).clean().translate((x,y,z))
 assert b.isValid() and len(b.Solids())==1
 v=[]
 for j,(a,s) in enumerate([(1,1),(-1,1),(-1,-1),(1,-1)]):
  for ang in np.linspace(pi*j/2,pi*(j+1)/2,7):
   v.append([x+a*(w/2-corner)+(corner-thick*.5)*np.cos(ang),y,z+s*(h/2-corner)+(corner-thick*.5)*np.sin(ang)])
 v.append(v[0])
 return (k+' '+name,b,'#A4A9AF','Ties'),dict(id=k,group='Ties',label=name,color='#A4A9AF',diameter=1.6,points=np.round(v,3).tolist(),length=round(sum(np.linalg.norm(np.diff(v,axis=0),axis=1)),2))
def pi_straps():
 # Sweep the same width through the two 51C undercuts. Upper closure represents the loose fitted loop.
 for j,(l,r,y,h) in enumerate([(-328.34,-311.09,5.1,12.1),(-307.5,-293.5,-1.65,18.0)]):
  base=-574.4
  b=cq.Workplane('XY').box(r-l+1,3.6,h+3.95).edges('|Y').fillet(3.9).val().cut(cq.Workplane('XY').box(r-l-1,4.5,h+1.95).edges('|Y').fillet(2.9).val())
  # The upper section fans to follow the cable turn above the shelf.
  if j==1:dx0=-4.55;dx1=7.75
  else:dx0=.0;dx1=-3.1
  d=.62
  def side(off):
   L=l-off;U=r+off;zz=base-3.45-off
   a=cq.Workplane('XZ',origin=(0,y+1.8,0)).moveTo(L,base-.05).threePointArc((l+3.4-(3.4+off)/2**.5,base-.05-(3.4+off)/2**.5),(l+3.4,zz)).lineTo(r-3.4,zz).threePointArc((r-3.4+(3.4+off)/2**.5,base-.05-(3.4+off)/2**.5),(U,base-.05))
   return a.lineTo(U+dx1,base+h+off-3).lineTo(U+dx1-3,base+h+off).lineTo(L+dx0+3,base+h+off).lineTo(L+dx0,base+h+off-3).close().extrude(3.6 if off>0 else 4.4).val()
  b=side(d).cut(side(-d).translate((0,.4,0))).clean()
  hd=cq.Workplane('XY').box(5.5,5.2,3.7).edges('|Y').fillet(.6).translate(((l+r+dx0+dx1)/2,y,base+h+1.8)).val()
  b=b.fuse(hd).clean()
  assert b.isValid() and len(b.Solids())==1
  pts=[[l,y,base],[l+1,y,base-2.55],[l+3.4,y,base-3.45],[r-3.4,y,base-3.45],[r-1,y,base-2.55],[r,y,base],[r+dx1,y,base+h-3],[r+dx1-3,y,base+h],[l+dx0+3,y,base+h],[l+dx0,y,base+h-3],[l,y,base]]
  k='TU'+str(j+1);label='Pi tie '+str(j+1)+' at 51C'
  yield (k+' '+label,b,'#A4A9AF','Ties'),dict(id=k,group='Ties',label=label,color='#A4A9AF',diameter=1.6,points=pts,length=round(sum(np.linalg.norm(np.diff(pts,axis=0),axis=1)),2))
def hw():
 data=[]
 for k,p,a,r,kw in T:
  if k in ['TLF1','TLF2','TD130','TD276']:
   low=-520.75 if k.startswith('TD') else (-519 if k=='TLF1' else -523.3)
   high=-508.78;h=high-low;w=10.5
   data.append(roundedband(k,(p[0],p[1],(low+high)/2),3.5,w,h,3.6))
   continue
  if k in ['TM07','TM08','TM09','TM18']:
   route='M08' if k=='TM18' else 'M04'
   q=detailed(R[route],.28);j=np.linalg.norm(q-p,axis=1).argmin();a=unit(q[j+1]-q[j-1]);p=q[j];r=R[route]['diameter']*.5+.77
  if k.startswith('TM') and int(k[2:])<7:r+=.22
  if k.startswith('TM') and int(k[2:])>13:r+=.28
  if k in ('TZ4','TZ3','TZ1','TZ2','TZ0','TP3','TA1','TA2','TA3'): # snap each restraint to its revised cable center
   wire={'TZ4':'Z4','TZ3':'Z3','TZ1':'Z1','TZ2':'Z2','TZ0':'Z0','TP3':'PU2','TA1':'A21','TA2':'A21','TA3':'A32'}[k]
   points=detailed(R[wire],.7);n=np.linalg.norm(points-p,axis=1).argmin();p=points[n];a=unit(points[min(n+2,len(points)-1)]-points[max(n-2,0)])
  data.append(tag(k,p,a,r,.46 if k.startswith('TM') else .59,2.2 if k.startswith('TM') else 3.1))
 data.extend(list(pi_straps()))
 for k,o in R.items():
  if o['key']!='earth':continue
  q=[s for s in o['segments'] if len(s)==2 and np.linalg.norm(s[1]-s[0])>7]
  for j,(p,e) in enumerate(q):
   if j%2 and j!=len(q)-1:continue
   data.append(tag('PE'+k+str(j),(p+e)*.5,unit(e-p),o['diameter']/2+.11,.1,4,'Mains','#FFF200','PE yellow identification'))
 return data
def output():
 revised()
 ass=makecables();assert len(ass)==len(R)
 pack()
 h=hw()
 raw=json.loads(Path('view.json').read_text());raw.extend([a[1] for a in h]);Path('view.json').write_text(json.dumps(raw))
 ass.extend([a[0] for a in h])
 print('parts',len(ass),flush=True)
 model=cq.Assembly(name='60 Chainless wiring')
 for name,s,col,grp in ass:
  c=[int(col[n:n+2],16)/255 for n in (1,3,5)]
  model.add(s,name=name,color=cq.Color(*c))
 model.export('60 Chainless wiring.step',write_pcurves=False)
 print('EXPORTED',flush=True)
if __name__=='__main__':output()
