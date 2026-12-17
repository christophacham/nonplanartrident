from pathlib import Path
from wire import *
import json,base64
s=np.load('bundled.npz')
data=[]
for i,(xy,ctrl,st) in enumerate(zip(a['xy'],a['ctrl'],a['stat'])):
 hose=fine@ctrl; wire=W@s['ctrl'][i]
 p=np.round(hose[::5],1);q=np.round(wire[::4],1)
 data.append(dict(x=round(xy[0]+125),y=round(xy[1]+122.451),h=p.tolist(),w=q.tolist(),r=round(st[1],1),g=round(st[2],1),l=round(s['st'][i,0],1),c=round(s['st'][i,1],1)))
def uri(path):return 'data:image/png;base64,'+base64.b64encode(path.read_bytes()).decode()
src=Path('motion.html').read_text().replace('DATA_HERE',json.dumps(data,separators=(',',':'))).replace('CFD_IMAGE',uri(out/'Nozzle airflow.png')).replace('ROUTE_IMAGE',uri(out/'Route.png'))
(out/'Travel and flow.html').write_text(src)
