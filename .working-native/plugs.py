import json
p=json.load(open('../.working-seated/n4.json'))
caps=[]
def cap(k,x0,x1,y0,y1,z0,z1):
 caps.append([k,[x0,y0,z0],[x1,y1,z1]])
for i in range(5):
 k='Z'+str(i);y=p[k][-1][1]
 cap(k+' motor header',-79.7,-74.15,y-5.95,y+5.95,-536.4,-534.8)
for i in range(3):
 k='F1'+str(i);y=p[k][-1][1]
 cap(k+' fan signal',-171.9,-164.8,y-2.71,y+2.71,-535.6,-534.8)
cap('B01 B02 bed sensor',-141.2,-134.15,223.27,228.75,-536,-534.8)
cap('S12 servo signal',-141.2,-134.15,236.05,241.4,-536,-534.8)
cap('K02 K03 CAN plug',-157.5,-147.8,279.856,280.6,-535.6,-528.55)
cap('PU2 USB plug',-100.15,-91.55,279.804,282.5,-531.5,-526.5)
for a,b,k in [(-189.2,-184.6,'heater'),(-194,-189.5,'thermistor'),(-201.2,-197.2,'fan'),(-218.5,-214.05,'probe'),(-217.4,-213,'motor')]:
 keys={'heater':['H01','H02'],'thermistor':['H03'],'fan':['H04','H05'],'probe':['H06'],'motor':['H07']}[k]
 z=[p[j][-1][2] for j in keys]
 cap(' '.join(keys)+' '+k,a,b,212.72,213.798,min(z)-1.46,max(z)+1.46)
json.dump(caps,open('plugs.json','w'))
