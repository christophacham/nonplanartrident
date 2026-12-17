from makefilm import *
def shotdetail():
 setupgl(922,700,1.6)
 for name,idx,fn in [('upper3',5*101,'out'),('return',5*101+100,'ret')]:
  d=np.load(name+'.npz');xy=d['xy'][idx]
  print(name,xy)
  for j,(a,ct,hg)in enumerate([([.42,-.66,1.32],[-265,303,-67],307),([.1,-.1,1.6],[-267,295,-65],301),([.8,-.24,.87],[-265,307,-55],288)]):
   eye=unit(np.array(a));ex=unit(np.cross([0,0,1],eye));ey=np.cross(eye,ex)
   shot=show(xy,d['x'][idx],target=ct,height=hg,R=np.stack([ex,ey,-eye]));shot.save(fn+str(j)+'.png')
 pics=Image.new('RGB',(1030,1173),'white')
 for j in range(3):
  for i,fn in enumerate(['out','ret']):pics.paste(Image.open(fn+str(j)+'.png').resize((514,390)),(i*515,j*391))
 pics.save('samples.png')
if __name__=='__main__':shotdetail()
