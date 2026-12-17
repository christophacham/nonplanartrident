from pathlib import Path
import os
p=Path(os.environ['FF'])/'Source'
f=p/'export_forks.py'
s=f.read_text().replace('def files():',"""def volume(g):
    from OCP.GProp import GProp_GProps
    from OCP.BRepGProp import BRepGProp
    v=GProp_GProps()
    BRepGProp.VolumeProperties_s(g.wrapped,v,1e-8)
    return v.Mass()
def files():""").replace('assert test.isValid() and abs(test.Volume()-g.Volume())<0.1',"""print('STEP volume',volume(new),volume(test),flush=True)
        assert test.isValid() and len(test.Solids())==1 and abs(volume(test)-volume(new))/volume(new)<1e-5""")
f.write_text(s)
f=p/'render_fork.py'
s=f.read_text().replace("if bounds(l)[1][2]<-6 and abs(bounds(l)[0][1])<14","if ('T8 flange' in n or bounds(l)[1][2]<-6) and abs(bounds(l)[0][1])<14").replace('(.34,.82,-1.24),(0,1,0),1400,620','(.45,-.85,-1.35),(0,-1,0),1400,640').replace('SetFeatureAngle(46)','SetFeatureAngle(28)').replace('SetSpecular(.22','SetSpecular(.15')
f.write_text(s)
