from pathlib import Path
import json,base64,gzip,subprocess,shutil,math,csv
import numpy as np
from scipy.spatial import cKDTree
lib=Path('../.working-wire-sources')
directory=Path('kit')
def readcsv(name):return list(csv.DictReader((directory/(name+'.csv')).open(encoding='utf-8-sig')))
def fromjson(s):return json.load(open(s+'.json'))
def savecsv(file,what,data):
 with (directory/(file+'.csv')).open('w',encoding='utf-8-sig',newline='')as f:
  w=csv.writer(f);w.writerow(what);w.writerows(data)
net=readcsv('67 R2 from-to');geo=readcsv('68 R2 channels')
group={r['Wire ID']:r for r in readcsv('Wire lengths')}
controls=fromjson('../.working-seated/kit/Source/Inspection paths');old={r['id']:r for r in controls}
models={};plugs={};ties={};links={};rows=[];pins=[];assembly=[];spans=[];ports={}
for r in geo:
 k=r['ID'];n=r['Label'];lo=list(map(float,[r['X'],r['Y'],r['Z']]))
 if r['Class']=='Strap':
  ties[k]=n
  continue
 if r['Class'] not in ('Mock','Plug'):continue
 hi=list(map(float,[r['Radius'],r['Y2'],r['Z2']]))
 if k=='PL16':hi[2]+=.413
 if k=='PL17':hi[2]+=.526
 (models if r['Class']=='Mock' else plugs)[k]=(n,lo,hi)
 links[k]=[]
portdict={'J1':'J1','BAY':'J4','J5L':'J5L','J5N':'J5N','J5P':'J5P','J6':'J6','J7':'J7','J8':'J8','TB':'PL9','OCTCAN':'PL11','OCTUSB':'PL12','SHTHE':'PL13','SHTTEMP':'PL14','SHTFAN':'PL15','SHTPROBE':'PL16','SHTMOT':'PL17','FAN1':'PL6','FAN2':'PL7','FAN0':'PL8','MOTOR0':'PL1','MOTOR1':'PL2','MOTOR2A':'PL3','MOTOR3':'PL4','MOTOR4':'PL5'}
for r in net:
 k=r['Wire ID'];ports[k]=[]
 for side in ['From','To']:
  ref=r[side+' Ref'];pin=r[side+' Pin']
  if ref in portdict:
   m=portdict[ref];links[m].append(k);ports[k].append(m)
   if ref=='BAY':
    j='J4'+{'L':'a','R':'b','G':'c','V':'c'}[pin[0]];links[j].append(k);ports[k].append(j)
def box(k,n,a,b,ids,kind='Mockups'):
 rows.append(dict(id=k,group=kind,color='#fa9928' if kind=='Mockups' else '#566470',label=n,diameter=4,length=0,points=[a,b],mid=np.mean([a,b],0).tolist(),span=np.subtract(b,a).tolist(),links=ids))
for k,(n,a,b)in models.items():box(k,n,a,b,links[k])
for k,(n,a,b)in plugs.items():box(k,n,a,b,links[k],'Plug envelopes')
savecsv('Mockup register',['Tag','Unverified item','Wire IDs','X min','Y min','Z min','X max','Y max','Z max'],[[k,n,' '.join(links[k]),*a,*b]for k,(n,a,b)in models.items()])
fixtures={r['Tie ID']:r for r in csv.DictReader(open('../.working-seated/kit/Tie positions.csv',encoding='utf-8-sig'))}
def project(points):
 p=np.array(points);s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(p,axis=0),axis=1))];ss=np.linspace(0,s[-1],int(s[-1]*4+2))
 return np.array([np.interp(ss,s,u)for u in p.T]).T,ss
bins=[]
for w in fromjson('paths'):
 k=w['id'];r=group[k];w['group']=r['Circuit']
 p,s=project(w['points']);w['length']=float(r['Onshape length mm']);w['label']=r['Function'];w['tags']=ports[k]+[n for n in r['Existing tie IDs'].split()if n in ties]
 w['fromto']=r['From']+'/'+r['From pin']+' → '+r['To']+'/'+r['To pin']
 w['note']=w['fromto']+'  ·  '+str(round(w['length'],1))+' mm'
 w['check']=r['Verification']
 anchors=[]
 for label in w['tags']:
  if label not in ties:continue
  pts=old[label]['points'];f=fixtures[label];ctr=np.array([float(f[c+' mm'])for c in ['X','Y','Z']]);m=np.array(pts)
  if label.startswith('HX'):
   zmax=m[:,2].max();zmin=m[:,2].min()
   i=int(label[2:]);webs=fromjson('../.working-seated/kit/Source/Controls')['webs']
   ang=-math.radians(webs[i][2]);U=np.array([math.cos(ang),math.sin(ang)]);V=U[::-1]*[-1,1]
   pp=(p[:,:2]-ctr[:2]);dist=abs(pp@V)+np.maximum(abs(pp@U)-4.9,0)+np.maximum(zmin-p[:,2],0)+np.maximum(p[:,2]-zmax,0)
   j=dist.argmin();assert dist[j]<.5,(k,label,dist[j]);width=abs(pp[j]@U)+w['diameter']/2
   if width>5.12 or p[j,2]-w['diameter']/2<zmin+.2:print('review',k,label,width,p[j,2]-w['diameter']/2-zmin)
  else:
   c=m.mean(0);j=np.linalg.norm(p-c,axis=1).argmin()
  anchors.append((s[j]/s[-1]*w['length'],label))
 anchors.sort()
 for (a,b),(x,y) in zip([(0,r['From'])]+anchors,anchors+[(w['length'],r['To'])]):
  q=x-a;spans.append([k,b,y,round(q,1),'No intermediate tie'if not anchors else 'Review'if q>=125 else 'Short interval'])
 rows.append(w)
for k,n in ties.items():
 o=old[k];o['label']=n;o['group']='Existing restraints';o['links']=n.split() if k!='TU2' else ['REFS52'];rows.append(o)
for o in fromjson('../.working-wire-sources/extra'):
 k=o['id']
 if k=='REFS37' or 'yellow' in o['label']:continue
 owner='42' if k=='REFS42' else '52'if k=='REFS52'else '20'
 cross={'REFS42':'K02 K03 K04 K05','REFS52':'USB1','REFSB11':'A34','REFSB12':'A33','REFSB13':'A32','REFSB14':'B01','REFSB15':'B02'}.get(k,'')
 o['group']='Retained in '+owner;o['links']=cross.split();o['note']='Assembly '+owner+'  ·  '+str(o['length'])+' mm  ·  '+cross
 assembly.append([owner,k,o['label'],cross,o['length'],*o['points'][0],*o['points'][-1]])
 rows.append(o)
savecsv('Retained segments',['Owner','Segment','Description','Connected wire IDs in 65','Reference path mm','X start','Y start','Z start','X end','Y end','Z end'],assembly)
savecsv('Restraints',['Tie','Type','X mm','Y mm','Z mm','Width mm','Attached wire IDs'],[[k,fixtures[k]['Feature'],*[fixtures[k][i+' mm'] for i in ['X','Y','Z','Width']],t]for k,t in ties.items()])
savecsv('Support review',['ID','From','To','Path mm','Review flag'],sorted(spans,key=lambda a:-a[3]))
print('models',len(models),'plugs',len(plugs),'ties',len(ties),'runs',len(group),'refs',len(assembly))
print(sorted(spans,key=lambda a:-a[3])[:8])
assert len(set(r['id']for r in rows))==len(rows) and all(links.values())
v=Path('../.working-native/viewer.py').read_text();frag=v[v.index("js=(lib/"):v.index("shutil.copy2('64")]
frag=frag.replace('377a17e08cb700dc8c6e80c0','5baf74732c60b3c338fd693b').replace('Cable interfaces','Full harness · 65').replace('Driver and distribution interfaces','Direct fan connections').replace('Interfaces.html','Trace wiring.html')
js2="""js=js.replace("r.mid?(r.group===","r.note?r.note:r.mid?(r.group===").replace("box.append(buttons);","box.append(buttons);if(r.check)box.append(el('p','help',r.check));").replace("r.group+' '+r.label+' '+r.id","r.group+' '+r.label+' '+r.id+' '+(r.fromto||'')+' '+(r.tags||[]).join(' ')").replace("openGroups.add('Mockups')","openGroups.add('Cooling')").replace('Amber means unverified','Select a wire or connector').replace('Select a mockup to highlight the routes that meet it. Use Isolate to trace the group.','Search by wire ID, connector or tie. Amber marks unverified hardware.').replace('The amber blocks show the space and handoffs to check. Verify actual devices and pinouts before use.','Lengths follow the parked CAD path. Check the physical pins and leave service slack.')
"""
frag=frag.replace("Path('view.js')",js2+"Path('view.js')")
exec(frag)
