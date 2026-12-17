from mo75 import *
geom()
scenes=[(installed(),[26,-142,-51],[0,-17,23],80),(installed('D'),[28,83,-132],[0,-15,12],49),(body,[57,84,-75],[0,-21,14],40),(body,[46,107,63],[0,-22,16],35),(separated(),[36,114,-60],[1,-15,12],51),(installed(),[47,-117,-20],[0,-14,32],89)]
im=Image.new('RGB',(1240,1240),'#f9f9f9')
for i,(m,o,t,f)in enumerate(scenes):
 a,_=show(m,np.array(o)+t,np.array(t),f,605,399);im.paste(a,(i%2*620,i//2*413))
im.save('preview75/study.jpg',quality=94)
