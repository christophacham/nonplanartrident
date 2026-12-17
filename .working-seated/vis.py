from sheet import *
modules=Path('../layerbench/web/node_modules')
def display(a,review):
 s=(lib/'inspect.js').read_text()
 s=s.replace('const arc=new','const arc=new').replace(" bay:["," side:[[-195,175,-537],[1,0,0],[0,0,1],141,503,'Right side   ·   Deck at Z −508 mm'],\n bay:[").replace("name==='bay'||name==='pi'","name==='bay'||name==='pi'||name==='side'")
 s=s.replace("if(controls)controls.dispose();","if(controls)controls.dispose();if(name==='side'){mode='off';$('hardware').value='off'}else if(preset!==undefined&&mode==='off'&&name==='bay'){mode='dim';$('hardware').value='dim'}")
 p=(lib/'layout.html').read_text().replace('<button data-p="bay">Bay</button>','<button data-p="bay">Bay</button><button data-p="side">Side</button>')
 if review:
  s=s.replace("Math.max(.18,r.diameter*.5)","(r.marker?2.0:Math.max(.18,r.diameter*.5))").replace("m.opacity=selected&&!single?.16:1","m.opacity=selected&&!single?.14:r.marker?1:r.group==='Cable paths'?.26:.93")
  s=s.replace("r.length.toLocaleString(undefined,{maximumFractionDigits:1})+' mm path  ·  '+r.diameter+' mm reference'","r.note")
  s=s.replace("Inspect a route",str(len(ties))+" existing fixtures in use").replace("Choose a wire here or on the model. Use Only to isolate a group.","Green ties use existing slots. Purple leads have no tie. Red and amber mark spans of at least 125 mm.").replace("Bay views cut away the upper frame. Choose Whole to see the full run.","Select any colored span for its length. The threshold is a review aid.").replace("Dimmed hardware reveals hidden runs. Choose Solid to check their depth.","The bed loop and free toolhead sweep must still move.")
  p=p.replace('Wiring inspection','Support map').replace('Static CAD · Routing study only','Tie markers enlarged').replace('href="Sources.md"','href="Wiring.html"').replace('Wiring guide','View wiring').replace('<h2>Wiring</h2>','<h2>Support</h2>')
 else:
  p=p.replace('href="Sources.md"','href="Support map.html"').replace('Wiring guide','Support map')
  s=s.replace("Inspect a route","Inspect the deck").replace("Choose a wire here or on the model. Use Only to isolate a group.","Select Side to see the profile. Choose a cable or tie to follow it through the printer.")
 Path('route-view.js').write_text(s)
 subprocess.run([str(modules/'.bin/rolldown'),'route-view.js','--minify','--format','iife','--platform','browser','--file','route.bundle.js'],check=True)
 p=p.replace('__LICENSE__',(modules/'three/LICENSE').read_text()+'\n'+(modules/'fflate/LICENSE').read_text()).replace('__BUNDLE__',Path('route.bundle.js').read_text().replace('</script','<\\/script')).replace('__ROUTES__',json.dumps(a,separators=(',',':')).replace('<','\\u003c')).replace('__CAD__',base64.b64encode(gzip.compress((lib/'context.slim.json').read_bytes(),compresslevel=5,mtime=0)).decode())
 (base/('Support map.html' if review else 'Wiring.html')).write_text(p)
display(rows,False);display(active,True)
