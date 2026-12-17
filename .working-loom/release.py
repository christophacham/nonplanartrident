from hardware import *
import shutil,zipfile,io,csv,subprocess
base=Path('kit')
source=base/'Source'
source.mkdir(exist_ok=True)
lib=Path('../.working-wire-sources')
revised()
rows=json.loads(Path('view.json').read_text());refs=json.loads((lib/'extra.json').read_text())
assert len(R)==80 and len(T)==37 and len(rows)==133 and len(refs)==27
shutil.copy2('60 Chainless wiring.step',base)
shutil.copy2(lib/'Sources.md',base)
shutil.copy2('../.working-wire-motion/Readme.md',base/'Upper routes.md')
shutil.copy2('../outputs/R2 250/Source/Voron LICENSE',base)
def enhance(data):
 for r in data:
  k=r['id']
  if r['group']=='Ties':
   label=next((desc for prefix,desc in [('TU','Pi rest'),('TD','24 V deck bridge'),('TLF','Left exhaust'),('TRF','Right intake'),('TP','Front electronics'),('TA','Power distribution'),('TZ','Stepper'),('TM19','Toolhead heater and sensor'),('TM20','Toolhead fan'),('TM','Upper loom')] if k.startswith(prefix)),'Wire')
   r['label']=label+' tie '+k
  if k.startswith('REFS'):r['label']=r['label']+' · existing'
  if k.startswith('F1'):r['label']+=' · provisional'
  if k.startswith('S1'):r['label']+=' · provisional'
 return data
whole=enhance(rows+refs)
assert len({q['id'] for q in whole})==160
fjson=source/'Inspection paths.json';fjson.write_text(json.dumps(whole))
subprocess.run([sys.executable,str(lib/'viewer.py'),str(fjson),str(base/'Wiring.html')],check=True)
page=(base/'Wiring.html').read_text().replace('href="Sources.md"','href="Guide.html"')
(base/'Wiring.html').write_text(page)
def outcsv(name,fields,rows):
 with (base/name).open('w',encoding='utf-8-sig',newline='')as f:
  w=csv.writer(f);w.writerow(fields);w.writerows(rows)
wireRows=[];tieRows=[]
for q in whole:
 k=q['id']
 if q['group']=='Ties':
  t=np.array(q['points'])
  tieRows.append([k,q['label'],*np.round((t.min(0)+t.max(0))/2,2),'Deck bridge' if k in ['TD130','TD276','TLF1','TLF2'] else 'Internal return in 51C' if k.startswith('TU') else 'Bundle position only, confirm anchor and lock access'])
  continue
 if 'yellow identification' in q['label']:continue
 o=R.get(k)
 kind='Existing sleeve or wire' if not o else 'Route envelope'
 if k.startswith(('A','E','S','F','V','H','K','D1')):kind='Verify terminal or interface'
 wireRows.append([k,q['group'],q['label'],q['color'],q['diameter'],round(q['length'],1),('' if not o or o['radius']>700 else round(o['radius'],2)),*np.round(q['points'][0],2),*np.round(q['points'][-1],2),kind])
outcsv('Route schedule.csv',['ID','Circuit','Routing reference','CAD color','Envelope OD, mm','Centerline, mm, excludes allowance','Smallest modeled turn radius, mm','From X','From Y','From Z','To X','To Y','To Z','Status'],wireRows)
outcsv('Tie positions.csv',['ID','Restraint','X (mm)','Y (mm)','Z (mm)','Fit check'],tieRows)
print(len(wireRows),len(tieRows))
records=[]
for o in R.values():
 records.append({**{k:o[k] for k in ['id','group','label','key','diameter']},'points':o['path'].tolist(),'bend':6.5 if o['id']=='M04' else o['bend']})
states=dict(routes=records,wraps=[[k,p.tolist(),a.tolist(),r] for k,p,a,r,_ in T])
(source/'Controls.json').write_text(json.dumps(states,indent=2))
h=Path('harness.py').read_text().split('def detailed')[0].replace('from scipy.spatial import cKDTree','').replace("sys.path[:0]=[str(Path(__file__).resolve().parent/p) for p in ('../.working-wire-headers','../.working-wire-motion')]","os.chdir(Path(__file__).resolve().parent)")
a=Path('article.py').read_text().split('if __name__')[0].replace('from finalize import *','')
a=a.replace("str((o['diameter'],o['segments']))","repr((o['diameter'],o['path'].tolist(),o['bend']))")
p=Path('hardware.py').read_text().replace('from article import *','')
p=p.replace('def output():','''def revised():
 data=json.loads(Path("Controls.json").read_text())
 for d in data["routes"]:
  add(d["id"],d["group"],d["label"],d["key"],d["diameter"],d["points"],d["bend"])
 for vals in data["wraps"]:tie(*vals)
def detailed(o,ds=1.):
 pts=o['points'];return np.vstack([*(np.linspace(x,y,max(1,math.ceil(np.linalg.norm(y-x)/ds)),endpoint=False) for x,y in zip(pts,pts[1:])),pts[-1]])
def output():''')
(source/'rebuild.py').write_text(h+'\n'+a+'\n'+p)
(source/'Original routes.json').write_text(json.dumps(refs))
