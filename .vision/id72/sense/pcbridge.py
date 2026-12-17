from pathlib import Path
p=Path('hardware.py')
s=p.read_text()
s=s[:s.index("add('Thermal cradle'")]+"""# PT3 hole pattern, USB location and socket centre from GroupGets board CAD.
# USB connector faces the back. Stand-offs give 11 mm rear clearance.
add('Bridge sensor plate',slab([-195,176,208],[42,60,4],3),blue,'bridge')
def pc3(n,g,c):
 g=g.rotate((0,0,0),(1,0,0),180).translate((-205.348,174.583,195))
 add(n,g,c,'bridge')
pcb=slab([10.3378,11.9253,.79],[25.7556,28.9306,1.58],2.54)
for i,(x1,y1) in enumerate([(0,0),(20.6756,0),(0,23.8506),(20.6756,23.8506)]):
 p1=np.array([x1,y1,0])
 pcb=pcb.cut(cyl(p1-Z,Z,1.1,4))
 pc3('M2 standoff '+str(i),cyl(p1-11*Z,Z,2.05,11).cut(cyl(p1-12*Z,Z,1.05,13)),titan)
 pc3('M2 head '+str(i),cyl(p1+1.58*Z,Z,1.8,1.1),titan)
pc3('PureThermal 3 USB carrier',pcb,bright)
pc3('USB C connector',slab([10.34,1.24,3.18],[9,7.3,3.2],.5),titan)
pc3('Lepton socket',slab([10.348,18.783,3.705],[10.78,10.6,4.25],.4),dark)
pc3('FLIR Lepton 3.5 envelope',slab([10.348,18.783,7.53],[12.7,11.8,3.4],.8),dark)
pc3('Lepton window',cyl(np.array([10.348,18.783,9.23]),Z,4.25,.77),'71301c')
for j,x1 in enumerate([-.99,21.77]):
 pc3('I O header clearance '+str(j),slab([x1,11.925,-4.25],[2.5,19.4,8.5],.35),'253545')
""" + s[s.index('# front stereo'):]
p.write_text(s)
f=Path('scene.js')
s=f.read_text().replace("A raised bridge points a TC001 towards the plate. A synchronized stereo module looks in from the front. The moving beam and hose can obstruct the image. Check the real lens centre and wiring.","PureThermal 3 and a radiometric Lepton 3.5 face the plate. USB-C runs to the PC. The front stereo pod is a separate USB option. Moving hardware can obscure the image.").replace("const views={","const views={\nthermal:[[.45,.65,-1],[-195,169,200],89,96,'USB thermal camera','The amber USB carrier accepts the separate Lepton 3.5 core. The four M2 spacers follow the carrier hole pattern. The plate, sensor envelope and cable clearance are fit studies.'],").replace("mode==='lens'&&","mode==='thermal'&&m==='bridge'||mode==='lens'&&").replace("['ref','z','lens']","['ref','z','lens','thermal']")
f.write_text(s)
f=Path('shell');s=f.read_text().replace('<button data-v=lens>Optics</button>','<button data-v=lens>Optics</button><button data-v=thermal>Thermal USB</button>');f.write_text(s)
