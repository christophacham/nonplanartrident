from pathlib import Path
s=Path('sweep4.py').read_text()
s=s[:s.index('dims=')]+"""dims={'C':(-70,-132,-8.4,8.6,18,14),'E':(-195,-263,-9.88,9.88,39,27),'F':(-72,-139,-9.88,9.88,33,29),'G':(-209,-262,-9.25,9.25,10,9)}
"""+s[s.index('def basis'):]
s=s.replace(" if k=='G':a=np.array([-9.,375.2,0]);n=X\n","").replace(' if k!="G" else 18.2/(d@n)','').replace("'G':(10,9)","'G':(8,7)").replace("'G':[-22,-10]","'G':[-19,-8]")
s=s.replace('13,-14.7,-33.2','14,-15.3,-33.05').replace('14,-32.,-49.3,6,105,-20.5,-32.2','14,-34.1,-50.1,6,105,-21.2,-32.9').replace('13,-20.8,-34.4','13,-21.4,-34.4').replace('25,-10.3,-20.,4.,56,-6.8,-15.4','12,-5.4,-15.2,4,37,-5.5,-12.9')
s=s.replace(" if k=='G':a=np.array([0.,379.99970015,0]);n=-Y\n t=12. if k=='G'else 6."," t=6.")
s=s[:s.index(" if k=='G':\n  a=np.array")]+s[s.index(' holes=[a+Z*h for h in (upper,lower)]'):]
s=s[:s.index("   if k=='G':")]+"""   g=g.cut(bore(q-n,n,s,1.8,10))
"""+s[s.index('  g=g.fuse(rib'):]
s=s.replace('g=g.fillet(r,edgesAt(g,z))','''g=g.fillet(r,edgesAt(g,z))
  if rev>=5:
   g=g.chamfer(.37,None,edgesAt(g,sa*flip))''')
s=s.replace('g=g.moved(tr)','''if rev>=5:
  x0,yy={'E':(7.2,-24.0),'F':(7.2,-42.),'C':(6.6,-28),'G':(6.3,-10.3)}[k]
  outer=plane([x0+A*sb,yy+Bs*sb,flip*sb],X*flip,Z*flip)
  tag=cq.Workplane(outer).text(k,8.6,.84,font="DejaVu Sans",kind="bold",combine=False).val().translate((0,0,-flip*.50))
  g=g.cut(tag)
 g=g.moved(tr)''')
s=s.replace('g=g.cut(cut)','''if rev>=5:cut=cut.chamfer(.75,None,[edge for edge in cut.Edges()if abs((np.array(edge.Center().toTuple())-o)@u)<1.e-4])
 g=g.cut(cut)''').replace('[20.7,20.7,3.4],1.4','[22.2,22.2,3.4],2.15')
s=s.replace("rev=4","rev=5")
Path('arm.py').write_text(s)
