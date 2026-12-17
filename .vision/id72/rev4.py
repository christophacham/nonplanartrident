s=open('sweep3.py').read()
s=s.replace("'C':(-70,-131,-8.3,7.95","'C':(-70,-131,-7.95,8.3").replace("'F':(-48,-137,-9.45,9.45,37,27)","'F':(-71,-137,-9.45,9.45,30,31)").replace("'G':(-210,-260,-6.3,9.5,10,9)","'G':(-213,-268,-11.4,10.,13,13)")
s=s.replace("a,n,_=system(k)","a,n,_=system(k)\n if k=='G':a=np.array([-9.,375.2,0]);n=X")
s=s.replace("if k=='F'else", "if k in 'FCG' else").replace("if k=='F' else", "if k in 'FCG' else")
s=s.replace(" if rev>=2 and k=='F':upper=-48;l1=21;l2=35\n","").replace(" if rev>=2 and k=='F':upper=-48\n","")
s=s.replace('rail=6/(d@n)','rail=6/(d@n) if k!="G" else 18.2/(d@n)').replace("F':(26,11)","F':(11,11)").replace("G':(8,7)","G':(10,9)")
s=s.replace("'F':(14,-25.3,-47.6,6,104,-21.7,-32.7,3.0)","'F':(14,-32.,-49.3,6,105,-20.5,-32.2,3.0)").replace("'G':(12,-5.4,-15.2,4,37,-5.5,-12.9,.4)","'G':(25,-10.3,-20.,4.,56,-6.8,-15.4,.4)").replace("[-19,-8]","[-22,-10]")
s=s.replace("if r<2 else 1.0","if r<2 else .46")
s=s.replace('a=r/np.sqrt(2);p=.44 if r<2 else .46','theta=np.radians(49.);a=r*sin(theta);p=.33 if r<2 else .57;top=r/cos(theta)-p*np.tan(theta)').replace('moveTo(-a,a).threePointArc((0,-r),(a,a))','moveTo(-a,r*cos(theta)).threePointArc((0,-r),(a,r*cos(theta)))').replace('lineTo(p,2*a-p).lineTo(-p,2*a-p)','lineTo(p,top).lineTo(-p,top)')
s=s.replace('(-1.3,-1.35),(-1.3,1.35)','(-1.05,-1.25),(-1.05,1.25)')
s=s.replace(" holes=[a+Z*h for h in (upper,lower)]",""" if k=='G':
  a=np.array([0.,379.99970015,0]);n=-Y
  # Canted plate wraps onto the open slot beside the cable channel
  q=(cq.Workplane('XY',origin=(0,0,-300)).moveTo(-30,a[1]).lineTo(19,a[1])
    .radiusArc((23,a[1]+4),-4).lineTo(23,450).lineTo(-30,450).close().extrude(150).val())
  g=g.cut(q)
 holes=[a+Z*h for h in (upper,lower)]""")
s=s.replace(' for q in holes:g=g.cut(bore(q-n,n,s,1.8,10))',''' for q in holes:
   if k=='G':
    g=g.cut(cyl(q-n,n,1.8,26),cyl(q+12*n,n,3.8,12))
   else:g=g.cut(bore(q-n,n,s,1.8,10))''')
s=s.replace('g=g.cut(B(o+u*1.7,[20.7,20.7,3.4],1.4,x=R[:,0],n=u))','''cut=B(o+u*1.7,[20.7,20.7,3.4],1.4,x=R[:,0],n=u)
 g=g.cut(cut)''')
s=s.replace("def mount(k,rev=1):","""def interface(k):
 a,n,_=system(k)
 if k=='G':a=np.array([0.,379.99970015,0]);n=-Y
 t=12. if k=='G'else 6.
 return a,n,t,[a+Z*h for h in dims[k][:2]]
def mount(k,rev=4):""")
open('arm.py','w').write(s)
