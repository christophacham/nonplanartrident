from pathlib import Path
p=Path('model.py')
s=p.read_text().replace('def rod():','''def ring(x=0.,z=0.,y=0.):
 return tube((x,y,z),Y,3.10,2.15,2.6)
def rod():''').replace(' return f,m,[]',''' for i,at in enumerate((14.75,18.15)):
  f.append(('Stationary spring spacer '+str(i+1),ring(*anchor,at),'B68944'))
  m.append(('Moving spring spacer '+str(i+1),ring(*hook,at),'B68944'))
 return f,m,[]''')
p.write_text(s)
p=Path('scene39.py');s=p.read_text().replace("length-8","length-8.2").replace('translate((0,0,4))','translate((0,0,4.1))').replace('top=eye.mirror','eye=eye.translate((0,0,.10))\n top=eye.mirror').replace("'roller':'C9D3DC',","").replace("'roller':'623 roller 3 x 10 x 4','roller screw':'M3 x 8 roller screw',","")
p.write_text(s)
p=Path('fgen.py');s=p.read_text().replace('[9,11,1,3,1,2]','[11,13,1,3,1,2]').replace('-3+4/sqrt(2)','-3+4.1/sqrt(2)').replace('25.7-4/sqrt(2)','25.7-4.1/sqrt(2)').replace('26-8/sqrt(2)','26-8.2/sqrt(2)')
p.write_text(s)
p=Path('sceneP.py');s=p.read_text().replace('4.0,np.linalg.norm(b-a)-4.0','4.1,np.linalg.norm(b-a)-4.1').replace('2.4*','2.3*').replace('np.array([a+2.3*','np.array([a+.1*e+2.3*').replace('np.array([b+2.3*','np.array([b-.1*e+2.3*')
p.write_text(s)
p=Path('proto.py');s=p.read_text().replace(" orient(fit(),'03 Fit coupon',Z,0)"," orient(fit(),'03 Fit coupon',Z,0)\n orient(ring(),'04 Spring eye spacer - print four',X,90)")
p.write_text(s)
p=Path('slicing.py');s=p.read_text().replace("if plate=='Red':jobs=[(1,160,155)]","""if plate=='Red':jobs=[(1,160,155)]
if plate in ('Fine','Graphite'):
 jobs.extend([(3,178+18*i,184+18*j) for i in range(2)for j in range(2)])""")
p.write_text(s)
p=Path('verify39.py');s=p.read_text().split('for h in (0,5.5,11):')[0];p.write_text(s)
