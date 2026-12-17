import flat
from flat import *
def setview(w=920,h=780,scale=1.6):
 setupgl(w,h,scale)
 a=flat.things['fixed'];v,f=pickle.load(open('corner/render.pkl','rb'))['fixed']
 X,Y,Z=v[:,:3].T
 hide=((Y<40)&(Z>-150))|((X<-379.85)&(Y<370)&(Z>-85))|((X<-379.75)&(Y<20))|((X>-10.2)&(Y<16))
 # crop the frame for a clear view of the rear-left corner
 hide|=(Y<100)&(Z>-205)
 surf=np.any(hide[f],1)
 flat.things['open']=vao(v,f[~surf])
 bed=(X>-340)&(X<-58)&(Y<295)&(Y>10)&(Z<-212)&(Z>-265)
 flat.things['bare']=vao(v,f[np.all(bed[f],1)])
 flat.things['all']=a
def switch(s):flat.things['fixed']=flat.things[s]
def renderone(num=0):
 setview()
 a=Image.new('RGB',(1380,876),'white')
 cams=[([.29,-1,.39],[-288,282,-122],260),([.005,-1,.43],[-265,286,-112],260),([.1,-.8,.63],[-279,287,-117],295),([.34,-.59,1.0],[-194,212,-150],492),
 ([-.62,.53,.29],[-320,280.8,-209.42],30),([-.85,-.22,.24],[-320,280.8,-209.42],30),([-.38,.05,0],[-320,280.8,-209.42],27),([.2,-.8,.07],[-320,280.8,-209.42],27),
 ([-.7,-.6,.21],[-320,280.8,-209.42],30),([.78,-.79,.16],[-320,280.8,-209.42],32),([-.87,.48,.26],[-320,280.8,-201],70),([-.3,-1,.43],[-320,280.8,-200],55)]
 for j,cam in enumerate(cams):
  switch('open' if j<4 else 'bare')
  im=shot(*cam);im.thumbnail((342,290));a.paste(im,((j%4)*345,(j//4)*292))
 a.save('corner/isolate.png')
if __name__=='__main__':renderone()
