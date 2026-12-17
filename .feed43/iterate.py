p=open('first.py').read().replace('cKDTree(hood)','cKDTree(np.vstack([hood,base+np.array([[0,60,124],[0,34,138],[-15,38,139],[15,38,139],[0,51,142]])]))').replace('w2=[6,70,320]','w2=[4,45,270]').replace('R+4.','R+6.').replace('-.023','-.023').replace('high[-10:,1]=399','high[-10:,1]=399').replace('ii,jj=np.triu_indices(N,7)','ii,jj=np.triu_indices(N,7)').replace('wt=np.array([.024,.044,.075,.025,.003])*[2,1,.5][j]','wt=np.array([.04,.075,.10,.055,.007])*[1,.5,.15][j]').replace('e=10*','e=24*').replace('*(20*err','*(48*err').replace('o+[-15,6,31]','o+[-19,-5,31]').replace('if mode: p0[2:5]+=np.array([1,1,1])*np.array(mode)','''if mode==1:
  p0[2:7]+=np.array([28,-19,-2])
  p0[2]=o+[10,12,30]
  p0[3]=o+[18,63,27]
  p0[4]=.6*p0[3]+.4*p0[6]
 if mode==2:
  p0[2:6]+=np.array([-12,-39,-12])
  p0[2]=o+[-5,-15,29]
  p0[3]=o+[-38,-30,25]
 if mode==3:
  p0[2:6]+=np.array([46,-26,-13])
  p0[2]=o+[21,0,29]
  p0[3]=o+[70,4,21]
  p0[4]=.45*p0[3]+.55*p0[6]
 if mode==4:
  p0[2:7]+=np.array([12,17,8])
  p0[2]=o+[-3,18,28]
  p0[3]=o+[-12,61,25]
  p0[4]=.5*p0[3]+.5*p0[6]''').replace('[-242,334,-76],[-209,354,-76]','[-254,343,-88],[-212,356,-79]').replace('p[62:]','p[59:]').replace('270,320,300','210,245,265')
open('flex.py','w').write(p)
