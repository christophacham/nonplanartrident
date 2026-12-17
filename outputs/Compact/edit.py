from pathlib import Path
p=Path('redesign.py');s=p.read_text().replace('(-28.10,-3.35).radiusArc((-24.5,-5.55),-4.05)','(-28.70,-3.35).radiusArc((-25.0,-5.55),-4.20)')
s=s[:s.index(' if k!=2:')]+''' if k==2:
  a=org.cut(box(-55.,110,-50,50,-40,80))
  s=profile(30.)
  # Twin load paths clear the nut flange and the block screw heads.
  sides=strip([(-91,16.9),(-91,51),(-84,51),(-53,31),(-39,16),(-45,10),(-52,10),(-79,10),(-88,13)],-15.5,15.5)
  sides=sides.cut(box(-98,-60.6,-11.95,11.95,-8,66))
  g=holes(s.fuse(sides))
 else:
  # Keep access to the off-centre flange, the tapped holes and counterbores.
  a=org.cut(box(-43.,110,-50,50,-40,80))
  s=profile(30.).cut(box(-101,-43.6,-50,50,-50,80))
  back=strip([(-68,20.4),(-68,26),(-44,24),(-39,15),(-43,-1),(-54,9),(-62,13)],5.35,17.0)
  back=back.cut(box(-78,-47.,4,18,16.,70))
  back=back.cut(tube(-51.42,7.5,-33,40,3.4)).cut(tube(-57.39,13.69,-33,40,4.6))
  bridge=strip([(-61,25),(-52,29.4),(-44,26),(-40,17),(-50,12),(-61,13)],10,16.5)
  bridge=bridge.cut(tube(-57.39,13.69,-33,40,4.6))
  if k==1:back=back.mirror('XZ');bridge=bridge.mirror('XZ')
  g=holes(s.fuse(back,bridge))
 res=one(a.fuse(g))
 return res
'''+s[s.index('def spacer'):];p.write_text(s)
