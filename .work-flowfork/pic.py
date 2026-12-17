from forks import *
import render_y as v
v.here=here
def view(k,ref=False):
 group=[('Body',previous.formed(k) if ref else formed(k),'35495e','z',k)]
 v.picture(v.resample(group),('Before' if ref else 'After')+str(k),(.49,-.94,.79),(0,0,1),1080,640,'eff3f6',1.12)
 if not ref:v.picture(v.resample(group),'Bottom'+str(k),(.35,.45,-1),(0,-1,0),1080,640,'eff3f6',1.12)
for k in (2,0):
 view(k);view(k,True)
