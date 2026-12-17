from clamp import *
import render_fork as v
d=Path.cwd()/'options2020'
(d/'Views').mkdir(exist_ok=True)
v.here=d
for name,holes in [('Clamp',hubHoles),('Bar',[(26,53),(26,53),(25,39)]),('Round90',[(25,39)]*3)]:
 t=6 if name=='Clamp' else 10
 if name=='Clamp':p=clamp()
 else:p=cq.importers.importStep(str(d/'Checks'/(name+'.step'))).val()
 r=[(name,p,'e7a23a'if t==6 else '91b9cd','bed',-1)]
 for k,row in enumerate(holes):
    for x in row:
        for n,h,c in [('screw',topScrew(x,0,t+1,t+6),'526778'),('washer',ring(t,t+1,2.66,5).translate((x,0,0)),'bed2de'),('nut',slot(5,True).translate((x,0,0)),'bcd0de')]:
            r.append((str(k)+' '+str(x)+' '+n,radial(h,k),c,'bed',-1))
    if name=='Clamp':
        r.extend([(n,g.translate((195,-155.8,311)),c,'bed',-1) for n,g,c in side(k)])
 for i in (25,62,99):
    g=geom('lift',i).translate((195,-155.8,311))
    r.append(('arm',one(g.intersect(box(-90,90,-65,85,-24,20))),'354858','bed',-1))
 v.picture(v.resample(r),name,(.38,.68,.82),(0,0,1),720,525,'f0f4f6',1.105)
