from verify import *
def boundscheck():
    rows=[]
    sheet=np.array([[x,y,-278.4]for x,y in [(-322,28.8),(-68,28.8),(-68,282.8),(-322,282.8)]])
    for t in range(31):
        for h in range(360 if t else 1):
            R,O,dz,s,Q,err=compute(t,h)
            corners=sheet@R.T+O
            # Conservative bound uses the underside of the parked beam for the whole plate.
            high=corners[:,2].max()
            a=-110-min(dz);b=90-max(dz)
            c=-170-high
            center=R@[-195,155.8,-278.4]+O-[-195,155.8,-278.4]
            rows.append([t,h,*dz,a,b,c,min(b,c-2),*center,*(s),*err])
    data=np.array(rows)
    for t in (0,10,15,20,25,30):
        q=data[data[:,0]==t];print('tilt',t,'lower',q[:,5].max(),'upper',q[:,6].min(),'beam including 2',q[:,8].min(),'Z0 failures',sum(q[:,8]<0),'peak XY',np.linalg.norm(q[:,9:11],axis=1).max())
    print('XY drift',data[:,9:11].min(0),data[:,9:11].max(0))
    print('max err',data[np.max(abs(data[:,-3:]),axis=1).argmax()])
    for t,h in [(20,5),(30,346),(30,0),(30,110)]:print(t,h,data[(data[:,0]==t)&(data[:,1]==h)])
    with (out/'V4 height screen.csv').open('w',newline='')as f:
        w=csv.writer(f);w.writerow(['Tilt','Heading','Z FL','Z FR','Z RR','Lower lift','Upper lift','Sheet to beam height','Upper after 2 mm allowance','Sheet center X drift','Sheet center Y drift','Sheet center Z drift','Slide FL','Slide FR','Slide RR','Tilt eye FL','Tilt eye FR','Tilt eye RR'])
        w.writerows(data.round(6))
boundscheck()
