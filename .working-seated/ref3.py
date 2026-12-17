from deck import *
d=json.load(open('run2.json'))
d['F00'][1]=[-373.2,376.8,-541]
d['F00'][2]=[-372.0,341,-538]
# Pull the two Pi and screen paths together across an exposed horizontal seam
for j in range(2):
 k='P0'+str(j+1);p=d[k]
 d[k]=p[:3]+[[-208+j*4,63,-531],[-192,65,-518-j*3],[-164+j*2.8,63,-519-j*3],[-164+j*2.8,47,-514-j*3],[-162+j*3,28,-519-j*3]]+p[-3:]
 k='P0'+str(j+3);p=d[k]
 d[k]=p[:3]+[[-169-j*3,15,-538],[-168-j*2.5,30,-524],[-168-j*2.5,51,-517],[-177-j*4,65,-515-j*2],[-210,62,-521-j*2]]+p[-3:]
# move inner feed to the next row
for j in range(2):
 k='S1'+str(j);p=d[k]
 d[k]=p[:1]+[[-155.8,211,-510-j*2.5],[-155.8,138,-510-j*2.5],[-151,91,-521-j*2.4],[-160,70,-515-j*2.35],[-202,70,-515-j*2.35]]+p[-2:]
# carry extra return and HE1 legs on 02 where possible
d['D12']=[d['D12'][0],[-218,68,-530],[-196,88,-524],[-203,106,-521.25],[-203,288,-521.25],d['D12'][-1]]
for j in range(2):
 k='C0'+str(j+1);p=d[k]
 d[k]=p[:1]+[[-180,151+j*5,-532.2],[-185,155+j*6,-519],[-200.5-j*5,168,-522],[-200.5-j*5,288,-521.4],[-188,296,-517-j*2.4],[-156,302,-515-j*4]]+p[-3:]
# mains from side fixed edge
d['A02'][-3:-1]=[[-304,338,-511],[-279,330,-511],[-279,345,-511],[-250,345,-511]]
# crossings underneath, clear prior clamp
d['Z0'][5][0]=-313.5;d['Z0'][4][0]=-313.5
d['Z0'][5][1]=222.3
# USB transfer at underside of the hexes
d['PU1'][-3:]=[[-233,151,-517],[-226,177,-517],[-192,177,-523]]
d['PU2'][0]=d['PU1'][-1];d['PU2'][1:3]=[[-173,177,-518],[-147,182,-513],[-147,200,-511.1]]
# keep the CAN breakout close to the surface
for i in range(4):
 k='K0'+str(i+2);p=d[k];Y=283.31 if i<2 else 268.04
 d[k]=p[:2]+[[-59+(1 if i<2 else -2),Y,-516-i*2],[-92,Y,-516-i*1.6],[-134,Y,-510-i*2.1]]+p[-2:] if i<2 else p[:2]+[[-59+(1 if i<2 else -2),Y,-516-i*2],[-85,Y,-514-i*1.6],[-117,Y,-511-(i-2)*2.7],[-146,Y,-514-(i-2)*2.7]]+p[-1:]
# Increase Y reach for right motor
d['Z1'][1]=[-14.1,376.1,-540]
Path('seed3.json').write_text(json.dumps(d))
