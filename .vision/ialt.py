from iopt import *
cs=[([-435,304,-67],121,34,3.8),([-438,332,-78],126,29,3.7),([-425,339,-94],128,27,3.6),([-454,303,-60],120,32,4),([-430,314,-93],124,29,3.65),([-418,324,-96],126,28,3.7),([-415,321,-109],126,27,3.65),([-397,322,-95],126,30,3.6),([-381,311,-95],126,32,3.6)]
matrix(cs,'ialt.jpg')
exec(Path("renderprint.py").read_text().split('vv=[];ff=[];off=0')[1].split("ray.D=D")[0].replace('for axis,','vv=[];ff=[];off=0\nfor axis,'))
bed(-305.8)
matrix(cs,'ialtprint.jpg')
matrix(cs,'ialtrear.jpg',[75,25])
