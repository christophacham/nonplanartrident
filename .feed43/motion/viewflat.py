from flat import *
import sys
def init(h=800,w=1000,scale=1.6):
 setupgl(w,h,scale)
 import flat
 a=flat.things['fixed'][0:];v,f=pickle.load(open('corner/render.pkl','rb'))['fixed']
 # Hide only the two foreground 2020s and posts in the inspection closeups.
 X,Y,Z=v[:,:3].T
 clip=((Y<10.2)&(Z>-41))|((X<-379.9)&(Z>-40.5)&(Y<290))|((X<-380)&(Y<10.5)) | ((X>-10.2)&(Y<10.5))
 # capture the rest of the left top extrusion whose endpoints are represented by triangles
 clip|=(X<-378)&(Z>-42)
 fg=np.any(clip[f],axis=1)
 flat.things['fixed']=vao(v,f[~fg])
def snap(cams):
 init()
 s=Image.new('RGB',(4*330,3*265),'white')
 for j,cam in enumerate(cams):
  im=shot(*cam);im.save('corner/scan%d.png'%j);im.thumbnail((329,263));s.paste(im,(j%4*330,j//4*265))
 s.save('corner/test.png')
cams=[([.45,-1,.35],[-290,292,-123],242),([.52,-1,.17],[-278,292,-117],243),([.87,-.43,.17],[-276,274,-118],238),([-.68,-1,.27],[-300,300,-115],244),([-.78,-.81,.28],[-320,280.8,-209],40),([-.73,.65,.30],[-320,280.8,-209],37),([-.8,.54,0],[-320,280.8,-209],25),([-.95,-.3,.2],[-320,280.8,-208],36),([.15,-.55,1.4],[-272,305,-75],228),([.12,-1,.69],[-270,267,-131],315),([-.91,-.34,.58],[-316,311,-120],265),([-.47,-.85,.50],[-278,293,-124],265)]
if __name__=='__main__':snap(cams)
