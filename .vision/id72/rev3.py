s=open('sweep2.py').read()
s=s.replace("'C':(-70,-131,-7.45,8.56","'C':(-70,-131,-8.3,7.95").replace("'F':(-69,-144","'F':(-48,-144")
s=s.replace('d=o-a;d[2]=0;L=np.linalg.norm(d);d/=L;s=np.cross(d,Z)','d=o-a-4.2*R[:,1];d[2]=0;d=unit(d);s=np.cross(d,Z)*(-1 if k==\'F\'else 1);L=(o-a)@n/(d@n)')
s=s.replace('U=upper-o[2];Lw=lower-o[2]', 'zz=o[2]-Bs*((o-a)@s);U=upper-zz;Lw=lower-zz')
s=s.replace('tr=plane(a+Z*o[2],d,s).location','''# spin the print so the exposed cheek is on top
 zz=o[2]-Bs*((o-a)@s)
 flip= -1 if k=='F' else 1
 tr=plane(a+Z*zz,d,s*flip).location''').replace('wc=np.array([A,Bs,1])','wc=np.array([A,Bs,flip])')
s=s.replace('[(sb,1.35)]',"""[(sb*flip,{'E':1.48,'F':1.28,'C':.82,'G':1.52}[k])]""").replace('if z>0:g=g.fillet(r,edgesAt(g,z))','g=g.fillet(r,edgesAt(g,z))').replace('   else:g=g.chamfer(r,None,edgesAt(g,z))','')
# Narrow the arms for the high front station. Lift the lower rail and approach.
s=s.replace("'F':(-48,-144","'F':(-48,-137").replace("'F':(14,-25.6,-54.6,7,104,-21.4,-33.6,3.0)","'F':(14,-25.3,-47.6,6,104,-21.7,-32.7,3.0)")
s=s.replace("'F':(26,12)","'F':(26,11)").replace("F':[-28,-16]","F':[-27,-14]")
# Strengthen root at the foot and throat on short G
s=s.replace("G':(-211,-259,-6.5,9.4","G':(-210,-260,-6.3,9.5").replace("'G':(12,-6.,-14.6,3.8,37,-6.1,-12.4,.4)","'G':(12,-5.4,-15.2,4,37,-5.5,-12.9,.4)")
open('arm.py','w').write(s)
