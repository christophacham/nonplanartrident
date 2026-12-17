from popt import *
import popt
from PIL import Image,ImageDraw
from pview import put,save
popt.dualhead=head4010()
v0,f0=D['fixed'];bare=tri(v0,f0[keep[f0[:,0]]])
g=np.mgrid[0:251:5,0:251:5].T.reshape(-1,2);d=np.c_[g-[125,122.451],np.zeros(len(g))]
V=np.array([-195.004,153.251,-205.70])+d
by=d*[0,1,0];summ=[];details=[]
fig=Image.new('RGB',(1836,1326),'#f0f5f6');pen=ImageDraw.Draw(fig)
put(pen,46,20,'Can two cameras see the nozzle?',49,True)
put(pen,46,93,'First-layer geometry   /   5 mm XY sample spacing   /   77° field on camera 73   /   Rear of bed at the top',25)
legend=[('#147c75','Two or more views'),('#e19a40','One view'),('#bf4140','No view'),('#b3c3cf','Cutter area excluded')]
for j,(color,lab)in enumerate(legend):
 x=[48,501,835,1180][j];pen.rounded_rectangle([x,160,x+29,189],4,fill=color);put(pen,x+43,154,lab,24)
for idx,cp in enumerate([1,0]):
 configure(cp,7.7,True)
 titles=['CPAP','Dual 4010'];cfg=titles[idx]
 use=~((g[:,0]<16)&(g[:,1]<25)) if cp else np.ones(len(g),bool)
 cones=[];openlines=[]
 for p,r,l in [project(*c) for c in [lens(),*[cam(*k)for k in setup.values()]]]:
  orig=np.broadcast_to(p,V.shape);delta=V-orig
  fwd=delta@r.T
  cones.append(np.max(np.abs(fwd[:,:2])*[1,16/9],1)/fwd[:,2])
  valid=np.ones(len(V),bool)
  for sc,sh in [(bare,0),(ray.static['kit'],0),(ray.static['head'],d),(ray.static['beam'],by)]:
   valid&=cast(sc,orig-sh,delta)['tfar']>.99999
  openlines.append(valid)
 cones=np.array(cones);openlines=np.array(openlines)
 for h in [65,70,77,80,85,90,95,100,105]:
  a=np.array([np.tan(np.radians(h/2))]+[2.784/arg[3] for arg in setup.values()])
  ok=(cones<a[:,None])&openlines
  if h==77:
   for point,flag,bits in zip(g,use,ok.T):details.append([cfg,*point,int(flag),*bits.astype(int)])
  for j,(group,indices)in enumerate([('C + E + F',[1,2,3]),('73 + E + F',[0,2,3]),('73 + C + E + F',[0,1,2,3])]):
   nv=ok[indices].sum(0);dd=nv[use]
   row=[cfg,h,group,len(dd),int(ok[0,use].sum()),int((dd>=1).sum()),int((dd>=2).sum()),round(100*(dd>=2).mean(),2)]
   summ.append(row)
   if h!=77:continue
   print(row,flush=True)
   x=300+505*j;y=260+488*idx
   if not idx:put(pen,x+204,202,group,31,True,anchor='ma')
   if not j:
    put(pen,47,y+115,cfg,33,True)
    put(pen,47,y+172,f'{len(dd):,} points',24)
    put(pen,47,y+214,'No test print',23)
   for q,z,inc in zip(g,nv,use):
    xx=x+int(q[0]/5)*8;yy=y+400-int(q[1]/5)*8
    pen.rectangle([xx,yy,xx+7,yy+7],fill=legend[3 if not inc else 0 if z>1 else 1 if z==1 else 2][0])
   for n in (0,125,250):
    put(pen,x-13,y+403-(n//5)*8,str(n),16,anchor='rm')
   put(pen,x+204,y+417,f'{row[-1]:g}% with two or more views',22,True,anchor='ma')
put(pen,48,1231,'Ideal, empty-bed sightlines to a point 0.25 mm below the tip. A part, motion blur or a different lens crop may obscure it.',23)
put(pen,48,1271,'The front-left cutter zone is omitted for CPAP. XY samples describe sightlines, not a movement program.',22)
save(fig,'Nozzle map.jpg','pmap')
for file,header,rows in [('Nozzle sweep',['Head','HFOV 73','Camera group','Included samples','73 alone','At least one','At least two','At least two %'],summ),('XY visibility',['Head','X','Y','Included','73','C','E','F'],details)]:
 with open(out/(file+'.csv'),'w')as f:
  w=csv.writer(f);w.writerow(header);w.writerows(rows)
