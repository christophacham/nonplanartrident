from assemble import *
from pathlib import Path
import shutil
init('run13')
base=Path('kit');src=base/'Source';src.mkdir(exist_ok=True,parents=True)
for a in ['Voron LICENSE','Sources.md','Upper routes.md']:shutil.copy2(Path('../.working-loom/kit')/a,base/a)
orig=Path('../.working-loom/kit/Source/rebuild.py').read_text()
s=orig.split('def hw():')[0]
s+=Path('top.py').read_text().split("if __name__")[0].split('def anchor(')[-1].join(['\ndef anchor(','\n'])
s+='\ndef line('+Path('pick.py').read_text().split('def line(')[1].split('def find(')[0]
s+='\ndef drawn('+Path('loops.py').read_text().split('def drawn(')[1]+'''\ndef revised():
 global P,C,U,V
 data=json.loads(Path("Controls.json").read_text())
 P=np.array(data["webs"])
 C=P[:,:2]*[-1,1]+[-195,195];Angles=np.radians(-P[:,2]);U=np.stack([np.cos(Angles),np.sin(Angles)],axis=1);V=U[:,::-1]*[-1,1]
 for d in data["routes"]:
  add(d["id"],d["group"],d["label"],d["key"],d["diameter"],d["points"],d["bend"])
 return data
def hw():
 data=json.loads(Path("Controls.json").read_text())
 return [hextie(q) for q in data["ties"]]+[a for a in special() if a[1]['id']!='TU1']+[a for a in marker() if a[1]['id'] not in data["omitStripes"]]
'''+'\ndef output():'+orig.split('def output():')[-1].replace('60 Chainless wiring','61 Deck routed wiring')
(src/'rebuild.py').write_text(s)
records=[]
for o in R.values():records.append({**{k:o[k] for k in ['id','group','label','key','diameter']},'points':o['path'].tolist(),'bend':o['bend']})
(src/'Controls.json').write_text(json.dumps(dict(routes=records,webs=P.tolist(),ties=choice(),omitStripes=[]),indent=2))
print(len(choice()))
