from pathlib import Path
import sys,os,csv,math,numpy as np
import inverted as kin
p=Path(__file__).resolve().parent.parent
data=p/'Checks'
def save(n,header,rows):
    with open(data/(n+'.csv'),'w',newline='') as f:
        w=csv.writer(f);w.writerow(header);w.writerows(rows)
rows=[];mass=np.zeros(4);zweight=0
for i,r in enumerate(csv.DictReader((data/'Body volumes.csv').open())):
    n=r['part'];v=float(r['volume']);g=r['group']
    d=7.85
    if any(m in n for m in ['Hub -','2020 slot','MIC6','Roll carrier','Upper accessory','Stand-off','Stay spacer']):d=2.7
    if any(m in n for m in ['Loom stay','Compact stay','Rear tie 2.5 mm','Compact cable stay','Rail stop','MultiHead mount','Z fork','R38','R147']):d=1.07
    if any(m in n for m in ['T8 flange','bronze bush']):d=8.5
    if 'magnet' in n:d=3.8
    if 'heater' in n:d=1.35
    if n in ['Bed fitting R152','Bed fitting R165','Bed fitting R219']:d=2.4
    m=d*v
    rows.append([n,g,v,d,round(m,3)])
    if g=='z':zweight+=m
    else:mass+=m*np.array([1,*[float(r[i])for i in 'xyz']])
save('Mass estimate',['Part','Motion','CAD cm3','Assumed g per cm3','Estimated g'],rows)
com=mass[1:]/mass[0];m=mass[0]/1000
print('carried',m,'CG relative pin plane',com,'fork and z',zweight/1000,'total',m+zweight/1000)
materials={'ASA':1.07,'PLA':1.24,'PETG':1.27}
sizes=[('20 percent footprint',125,100,80,.25,1.6,1),('Quarter volume',250,250,200,.25,0,0),('Full envelope 25 percent infill',250,250,200,.25,1.6,1),('Solid envelope',250,250,200,1,0,0),('Stock cube 25 percent material',250,250,250,.25,0,0),('Stock cube solid',250,250,250,1,0,0)]
scenarios=[];cases=[('Empty',0,0,0,0)]
for kind,x,y,z,f,t,b in sizes:
    V=(x*y*z-(x-2*t)*(y-2*t)*(z-2*b)*(1-f))/1e6
    for name,rho in materials.items():
        payload=V*rho
        scenarios.append([kind,name,x,y,z,f,t,b,round(V,6),round(payload,5),round(m+payload,5),round(m+payload+zweight/1000,5)])
        if name=='PETG' and z<250:
            cases.append((kind,payload,0,0,z))
            if x==125: cases.append(('Small part near rear edge',payload,62.5,75,80))
save('Envelope loads',['Scenario','Polymer','X mm','Y mm','Z mm','Fill fraction','Wall mm','Top and bottom each mm','Polymer litres','Print kg','With carried bed kg','Total moving kg'],scenarios)
cen,pts,u=kin.geometry()
R0=pts-cen;g=9.80665
def skew(x):return np.array([[0,-x[2],x[1]],[x[2],0,-x[0]],[-x[1],x[0],0]])
def equation(t,h):
    R,O,dz,slide,_,_=kin.calc(t,h)
    joints=R0+np.outer(dz,kin.Z);guides=u@R.T
    A=np.zeros((9,9))
    for j in range(3):
        A[:3,j*3:j*3+3]=np.eye(3)
        A[3:6,j*3:j*3+3]=skew(joints[j]);A[6+j,j*3:j*3+3]=guides[j]
    # All carried mass approximated as fixed to bed. No carriage friction or bearing moments at pivot.
    B=[]
    for kind,pay,x,y,z in cases:
        pos=R@((com*m+np.array([x,y,79.6+z*.5])*pay)/(m+pay))+R@cen+O-cen
        fg=g*(m+pay)*kin.Z
        B.append(np.r_[fg,np.cross(pos,fg),np.zeros(3)])
    return np.linalg.solve(A,np.array(B).T).T.reshape(-1,3,3)
maxima=[]
for lim in (0,10,20,30):
 ar=np.array([equation(lim,k) for k in range(360 if lim else 1)])
 for j,(name,pay,x,y,z) in enumerate(cases):
    val=ar[:,j,:,:];s=np.linalg.norm(val,axis=2);i,l=np.unravel_index(s.argmax(),s.shape)
    maxima.append([name,lim,i,['FL','FR','Rear'][l],*np.round([s.max(),val[:,:,2].min(),val[:,:,2].max(),s.max()*.0425],4)])
    if lim in (0,30):print(maxima[-1][:4],np.round(maxima[-1][4:],2))
save('Joint loads',['Load','Tilt deg','Peak heading deg','Station','Largest resultant N','Lowest vertical reaction N','Largest vertical reaction N','Max carrier moment Nm'],maxima)
