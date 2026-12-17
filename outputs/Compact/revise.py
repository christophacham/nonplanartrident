from pathlib import Path
p=Path('redesign.py');s=p.read_text().replace('-60.6,','-59.7,')
s=s[:s.index('  back=strip')]+'''  inner=strip([(-69,19),(-65,24),(-59,27.4),(-49,29.6),(-39,16),(-41,-4),(-55,8),(-64,9)],5.8,17.6)
  inner=inner.cut(tube(-51.42,7.5,-33,45,3.55)).cut(tube(-57.39,13.69,-33,45,5.1))
  outer=strip([(-69,21),(-67,35),(-63,36),(-48,29.2),(-39,15),(-40,-3),(-48,6),(-62,11)],-22.2,-18.8)
  haunch=strip([(-53,10),(-47,24),(-38,16),(-32,-4),(-35,-13),(-45,-6)],-22.2,-10)
  outer=outer.fuse(haunch).cut(tube(-57.512,-6.808,-32,40,12.25))
  # trim to the front motor envelope, 0.6 mm nominal relief
  motor=box(-184.85,-141.15,-145.65,-101.50,-40,-11.2).translate((120,85,0)).rotate((0,0,0),(0,0,1),-TH[0])
  if k==1:inner=inner.mirror('XZ');outer=outer.mirror('XZ');motor=motor.mirror('XZ')
  g=holes(s.fuse(inner,outer)).cut(motor)
''' +s[s.index(' res=one'):]
p.write_text(s)
