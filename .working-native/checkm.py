from quick import *
from pathlib import Path
init(sys.argv[1]);load()
m=json.load(open('../.working-native/mock.json'));ports=json.load(open('../.working-native/port.json'))
cm=cmq()
for key,(label,mn,mx)in m.items():
 a=tr.creation.box(np.array(mx)-mn-.08);a.apply_translation(.5*(np.array(mx)+mn))
 print(key,check(a),sorted(cm.in_collision_single(a,return_names=True)[1]))
for key,(_,p)in ports.items():
 k,e=key.split('-')
 if np.linalg.norm(R[k]['points'][-int(e)]-p)>.01:print('MISSING',key)
