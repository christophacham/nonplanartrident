from pathlib import Path
import os,math
s=(Path(os.environ['AR'])/'Source/audit.py').read_text()
exec(s[:s.index('labels=')])
with (a/'Motion demands.csv').open('w') as f:
 w=csv.writer(f);w.writerow(['Tilt','Peak Z rate per degree tilt','Peak Z rate per degree heading','Shift heading X mm','Shift heading Y mm','Largest centered square for assumed 250 XY mm','Max first order pivot play range at 70um diametral fit mm'])
 for t in [0,5,10,15,20,25,30]:
    rate=[]; spin=[]; span=[];mv=[]
    def z(t,h):return ik.calc(t,h,0,120,120/3**.5,185-120/3**.5)[2]
    for h in range(360):
        rate.append(np.max(abs((z(t+.005,h)-z(t-.005,h))/.01)))
        spin.append(np.max(abs((z(t,h+.005)-z(t,h-.005))/.01)))
        mm,R,O,*_=pose(120/3**.5,t,h)
        p=(R@np.array([0,0,79.6])+O)[:2];mv.append(p)
        span.append(np.min(2*(125-abs(p))/abs(R[:2,:2]).sum(1)))
    line=np.round([t,max(rate),max(spin),*np.abs(mv).max(0),min(span),.07*2*42.5/23.9],4)
    w.writerow(line);print(line)
