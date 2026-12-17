from pathlib import Path
import json,sys,re,subprocess,base64,gzip,csv
lib=Path('../.working-wire-sources')
dest=Path('../outputs/R2 250/Chainless wiring')
rows=json.loads((dest/'Source/Inspection paths.json').read_text())
m={ 'TA1':5.69,'TA2':5.69,'TA3':5.2,'TZ0':6.28,'TZ1':13.25,'TZ2':10.93,'TZ3':18.03,'TZ4':4.34,'TP01':25.59,'TP02':20.14,'TP3':16.91,'TLF3':2.44,'TLF4':7.43,'TLF5':7.43,'TLF6':8.27,'TRF1':5.56,'TRF2':5.35}
fixture=['TLF1','TLF2','TD130','TD276','TU1','TU2']
# 17 bay wraps and 16 upper wraps in total 
ref=[]
for o in rows:
 k=o['id']
 if o['group']=='Ties':
  if k in m:
   g,c='Bay wraps only','#eb2c25'
   msg='About %.1f mm from the nearest modeled hardware. This loop surrounds the wires only. It does not hold the bundle to the printer.'%m[k]
  elif k in fixture:
   g,c='Through a fixture','#009b7b'
   msg='Passes through the internal return in the Pi cable rest.' if k.startswith('TU') else 'Passes under an integrated tie bridge on panel 02.'
  else:
   g,c='Upper wraps only','#fa9b13'
   msg='This collar is close to a rear frame anchor but does not pass through it.' if int(k[2:])<7 else 'This is a wrap around the harness. No physical attachment to the printer was modeled here.'
  o.update(group=g,color=c,note=msg,marker=True)
  ref.append((k,g,msg))
 else:
  if 'yellow identification' in o['label']:continue
  o.update(group='Wire paths',color='#495c73',note='%.1f mm of modeled route. A collar along the path is not necessarily an anchor.'%o['length'])
active=[o for o in rows if o.get('marker') or o['group']=='Wire paths']
active.sort(key=lambda a:['Bay wraps only','Upper wraps only','Through a fixture','Wire paths'].index(a['group']))
from collections import Counter
print(Counter(t[1] for t in ref))
s=(lib/'inspect.js').read_text()
s=s.replace("Math.max(.18,r.diameter*.5)","(r.marker?2.4:Math.max(.18,r.diameter*.5))")
s=s.replace("m.opacity=selected&&!single?.16:1","m.opacity=selected&&!single?.23:(r.marker?1:.68)")
s=s.replace("r.length.toLocaleString(undefined,{maximumFractionDigits:1})+' mm path  ·  '+r.diameter+' mm reference'","r.note")
s=s.replace("Inspect a route","6 of 39 ties use a fixture").replace("Choose a wire here or on the model. Use Only to isolate a group.","Red marks free wraps in the bay. Orange marks upper wraps. Green marks ties through printed fixtures.").replace("Bay views cut away the upper frame. Choose Whole to see the full run.","Select a tie to check its support. Tie thickness is exaggerated.").replace("Dimmed hardware reveals hidden runs. Choose Solid to check their depth.","This review shows the current CAD. Tie thickness is exaggerated.")
Path('audit-view.js').write_text(s)
base=Path('../layerbench/web/node_modules')
subprocess.run([str(base/'.bin/rolldown'),'audit-view.js','--minify','--format','iife','--platform','browser','--file','audit.bundle.js'],check=True)
p=(lib/'layout.html').read_text().replace('Wiring inspection','Cable support audit').replace('Static CAD · Routing study only','Tie markers enlarged').replace('href="Sources.md"','href="Wiring.html"').replace('Wiring guide','View wiring').replace('<h2>Wiring</h2>','<h2>Support</h2>')
p=p.replace('__LICENSE__',(base/'three/LICENSE').read_text()+'\n'+(base/'fflate/LICENSE').read_text()).replace('__BUNDLE__',Path('audit.bundle.js').read_text().replace('</script','<\\/script')).replace('__ROUTES__',json.dumps(active,separators=(',',':')).replace('<','\\u003c')).replace('__CAD__',base64.b64encode(gzip.compress((lib/'context.slim.json').read_bytes(),compresslevel=5,mtime=0)).decode())
(dest/'Support audit.html').write_text(p)
