from parts import *
def place(g):
 return g.translate((-126.699,160.316,-179.201)).rotate((0,0,0),X,-90).translate((0,53.5,95.595))
start('36')
for i in [217,333,48,65,83,206,264,375]:
 g=place(read('sht'+str(i)))
 add('FLY SHT36 V3 - '+('PCB' if i==217 else 'socket '+str(i)),g,'185458' if i==217 else 'e6dfcf','36')
for s in [-1,1]:
 p=(s*21.92,49.98,95.595)
 add('Board spacer '+str(s),tube(p,Y,2.85,3.52,1.65),gold,'36')
 add('Board screw '+str(s),bolt((s*21.92,54.835,95.595),(0,-1,0),3,10),silver,'36')
# Connector envelope on the two 5.08mm pitch feed holes, plus cable boot
x=-1.91
add('XT30 2+2 - socket envelope',box((x-8.2,54.85,110.2),(x+8.2,64.05,122.73),1.3),gold,'36')
add('XT30 2+2 - cable plug',box((x-8,55.0,122.73),(x+8,63.9,134.5),1.6),black,'36')
add('Umbilical boot',cq.Solid.makeCone(4.22,3.17,7,(x,59.45,134.5),Z),rubber,'36')
