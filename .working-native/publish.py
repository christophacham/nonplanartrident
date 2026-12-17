from pathlib import Path
import csv,json,re,shutil,ast,zipfile
top=Path('../outputs/R2 250');out=top/'Native wiring'
root='https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/'
main=root+'e1fc7d536dc0dd2fdafa8b66';ps=root+'377a17e08cb700dc8c6e80c0';fs=root+'de70e9f1741bd65628665f29';csvlink=root+'fff44dc2d3a7f2165ae6c9b6'
def read(s):return json.load(open(s+'.json'))
mocks=read("mock");ports=read('port');actual=read('ends');last=read('lastends')
joins={}
for s in Path('wirelog').read_text().splitlines():
 if s.startswith('MOCK'):
  joins[s.split()[1]]=set(ast.literal_eval(s[s.index('['):]))
for wire,(mock,point) in ports.items():assert wire.split('-')[0] in joins[mock],wire
assert sum(map(len,joins.values()))==len(ports)
segments={n['id']:n for n in read('native')}
older={r['ID']:r['Assigned ties'] for r in csv.DictReader(open(top/'Deck routed wiring/Route schedule.csv',encoding='utf-8-sig'))}
def classify(k,j):
 token=k+'-'+str(j)
 if token in ports:return 'MOCK '+ports[token][0]+'  '+mocks[ports[token][0]][0]
 if k.startswith('D0')and j:return 'Octopus input collar'
 if k in ['C01','C02']:return 'SSR lug' if j else 'HE1 output collar'
 if k in ['A31','A32'] and j:return 'SSR lug'
 if k in ['A20','A21','A22'] and j:return 'RS25 contact sleeve'
 v=actual[token][0]
 assert v[0]<.10,(token,v)
 n=v[1]
 if n.startswith('Plug'):return n.replace('Plug envelope  ','Plug ')
 return {'T f61':'Bed PE tail','T f62':'Bed neutral tail','T f63':'Bed heater tail','T f64':'Bed sensor A','T f65':'Bed sensor B','servo0':'Existing cutter lead','cpap1':'Existing CAN jacket','41 12':'Eco housing','fan7':'Right blower','fan1':'Left blower','2245 Pi and display':'Pi power header','0035 Pi and display':'Display power header','0033 Pi and display':'Display cable','2592 Pi and display':'Pi display cable'}.get(n,n)
with (out/'Endpoint register.csv').open('w',encoding='utf-8-sig')as f:
 w=csv.writer(f);w.writerow(['Wire ID','Onshape group','Label','Start or handoff','End or handoff','Mockup involved','Existing tie IDs','OD mm','Path mm before slack'])
 for g,items in read('groups').items():
  for k,d,c,label,pts in items:
   a=classify(k,0);b=classify(k,1)
   w.writerow([k,g,label,a,b,'Yes'if 'MOCK' in a+b else 'No',older[k],d,segments[k]['length']])
doc=f"""# R2 250 · Cable interfaces

[Main]({main}) · [62 Routed harness]({ps}) · [63 Cable routes and clips]({fs}) · [64 Harness points]({csvlink}) · [Interactive inspection](Interfaces.html)

**Orange parts are unverified hardware envelopes.** They give the cables a visible destination. They do not establish hardware availability, terminal selection, support, clearance in motion, protection or electrical suitability. Keep the printer unplugged for fitting. Have a qualified person verify the 230 V installation and protective bonds before use.

## Inspect the change

In Main, choose **01 - Wiring on** and inspect the gap between the large power supply and the Octopus. The sequence from the rear of the printer toward the display is J1, J2, J3. In the [viewer](Interfaces.html), select **Octopus**, then choose **J1** and **Isolate** to trace its nine cables. Choose **Show all** to restore the model. The viewer simplifies connector shapes. The live Onshape studio contains the modeled geometry.

| Marker | Meaning | What still needs confirming |
|---|---|---|
| J1 | 24 V distribution | Actual distribution parts, termination and physical retention |
| J2 | Two side blowers and Eco Turbo | Driver hardware, control interface and mounting space |
| J3 | Cutter servo | Actual power, signal and return interface |
| J4 | Manual bay fan control | Actual PCB outline and connectors. Its holes use the existing 41 × 34 mm pattern. J4a–c identify provisional terminal groups. |
| J5L, J5N, J5P | Three separate power distribution envelopes | Protected hardware, segregation and location |
| J6, J7 | Proposed frame and relay bonding locations | Metal contact and actual bond hardware |
| J8 | 5 V distribution by the RS25 | Real terminals, load capacity and space for the branches |

These eight groups include 13 amber blocks. Separate gray connector shells and sleeves indicate where jackets enter existing sockets. The amber locations reserve space only. No new tie points or mechanical carriers were added. The two rear returns and Pi USB transition remain the priorities for support checks. Leave the moving bed loop and toolhead sweep free to flex.

## Edit in Onshape

62 has seven circuit features. Double-click one, choose **Waypoint adjustments**, add a change and enter a wire ID and interior point index from 64. X, Y and Z offsets use printer axes. A zero radius override retains the scheduled value. **Centerlines only** switches that feature to guide curves. Restore the solid view after checking. The original terminal points are held fixed during interior edits. If equipment moves, update its terminal coordinates and recheck clearances. **R2 missing hardware** controls mockup highlighting.

63 calls [Onshape Routing Curve](https://cad.onshape.com/help/Content/PartStudio/routing_curve.htm) and the [Cable/Wire Routing utilities](https://cad.onshape.com/documents/3599036701247d65f0106997/v/9ec1ee8cde61123f8ffa66b4/e/90442c40b60ae694e2729d1f) from release 1.224.2. The Onshape [wiring workflow](https://www.onshape.com/en/resource-center/tech-tips/tech-tip-how-to-use-custom-features-for-wiring-in-onshape) describes full connector and pin assignment. These routes use explicit geometric handoffs. They are static at the parked pose and have no automatic pin assignments. The original 61 studio supplies the tie hardware only. Leave its source tab in place. The 60 and 61 assembly instances are suppressed.

The [endpoint register](Endpoint%20register.csv) describes all 80 runs. Short IDs on either end denote continuity across segments. The [mockup register](Mockup%20register.csv) lists envelope bounds and branch IDs. The [waypoint table](64%20Harness%20points.csv) is the uploaded source. The J6 frame envelope and the final two toolhead shell offsets are refined inside 63. Lengths are modeled paths before termination and motion allowances.
"""
(out/'Read me.md').write_text(doc)
shutil.copy2('bay.png',out/'Bay.png');shutil.copy2('junction.png',out/'Distribution.png')
index=top/'Read me.md';s=index.read_text()
block=f"""## Chainless wiring in Main

[62 Routed harness]({ps}) · [Interactive interfaces](Native%20wiring/Interfaces.html) · [Edit guide](Native%20wiring/Read%20me.md) · [Endpoint register](Native%20wiring/Endpoint%20register.csv)

In **00 Trident R2 250**, open Display states and choose **01 - Wiring on**, **02 - Wiring off** or **03 - Wiring and all four USB fit models**. The 62 harness has seven editable circuit features. Orange bodies mark unverified devices and interfaces. Keep 61 as the tie source. Its assembly instance and 60 are suppressed. The earlier [support study](Deck%20routed%20wiring/Support%20map.html) shows the previous revision. The rear returns and USB transition still need physical retention checks.
"""
s,n=re.subn(r'## Chainless wiring in Main\n.*?(?=\n## |\Z)',lambda _:block,s,flags=re.S);assert n==1
index.write_text(s)
assert len(list(csv.DictReader(open(out/'Endpoint register.csv',encoding='utf-8-sig'))))==80
print('Checked',len(ports),'wire ends at',len(joins),'interfaces. Records',len(segments))
