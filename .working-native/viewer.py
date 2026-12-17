from pathlib import Path
import json,base64,gzip,subprocess,shutil,math,csv
import numpy as np
lib=Path('../.working-wire-sources');directory=Path('../outputs/R2 250/Native wiring');directory.mkdir(exist_ok=True)
def fromjson(s):return json.load(open(s+'.json'))
models=fromjson('mock');ports=fromjson('port');coll=fromjson('groups')
models['J6'][2][2]=-516
links={k:[]for k in models}
for k,(j,pt)in ports.items():links[j].append(k.split('-')[0])
for j in ['J4a','J4b','J4c']:links['J4'].extend(links[j])
rows=[]
def body(k,name,a,b,c,g,ids):
 ctr=np.mean([a,b],0);points=[a,b]
 row=dict(id=k,group=g,color=c,diameter=5,length=0,points=points,label=name,links=ids,mid=ctr.tolist(),span=np.subtract(b,a).tolist())
 rows.append(row)
for k,(n,a,b)in models.items():
 body(k,n,a,b,'#f29a13','Mockups',links[k])
for i,(n,a,b)in enumerate(fromjson('plugs')):
 if i==15:b[2]+=.413
 if i==16:b[2]+=.526
 body('PL'+str(i+1),n,a,b,'#526274','Plug envelopes',n.split(' ')[:1])
base=fromjson('../.working-seated/kit/Source/Inspection paths');extra=fromjson('../.working-wire-sources/extra')
assignment={k:(g,title)for g,items in coll.items()for k,od,col,title,pts in items}
for o in fromjson('native'):
 k=o['id'];o['group'],o['label']=assignment[k];o['tags']=[m for m,v in links.items() if k in v];rows.append(o)
rows.extend([r for r in base if r['group'] in ['Deck hex','Deck bridge','Frame slot','Pi rest']]);rows.extend(extra)
assert len({r['id']for r in rows})==len(rows)
js=(lib/'inspect.js').read_text().replace(" bay:["," junction:[[-190,255,-532],[.17,-.27,-1],[0,-1,.27],190,198,'Octopus   ·   Driver and distribution interfaces'],\n side:[[-195,175,-537],[1,0,0],[0,0,1],152,515,'Side   ·   Use wires only to see behind skirts'],\n bay:[").replace("name==='bay'||name==='pi'","name==='bay'||name==='pi'||name==='side'||name==='junction'")
js=js.replace('  const path=new Sweep(r.pts);','''  if(r.mid){
    const geom=new T.BoxGeometry(...r.span);
    const mat=new T.MeshStandardMaterial({color:r.color,roughness:.59,metalness:.03});
    r.obj=new T.Mesh(geom,mat); r.obj.position.set(...r.mid); app.add(r.obj);
    const outline=new T.LineSegments(new T.EdgesGeometry(geom),new T.LineBasicMaterial({color:0x60401c,transparent:true,opacity:.52}));r.obj.add(outline);continue;
  }
  const path=new Sweep(r.pts);''').replace("s.visible=!!p&&","s.visible=!!p&&!selected.mid&&")
js=js.replace("const single=selected===r;","const single=selected===r||selected?.links?.includes(r.id)||selected?.tags?.includes(r.id);")
js=js.replace('  let last=null;\n  for(const p of r.pts){','''  if(r.mid && renderer){const ray=new T.Raycaster();ray.setFromCamera(new T.Vector2(2*x/b.width-1,1-2*y/b.height),camera);if(ray.intersectObject(r.obj,false).length)return r;continue}
  let last=null;
  for(const p of r.pts){''')
js=js.replace("r.length.toLocaleString(undefined,{maximumFractionDigits:1})+' mm path  ·  '+r.diameter+' mm reference'","r.mid?(r.group==='Mockups'?'Unverified hardware · ':'Plug envelope · ')+r.links.join(' · '):r.length.toLocaleString(undefined,{maximumFractionDigits:1})+' mm route  ·  '+r.diameter+' mm OD'+(r.tags?.length?' · '+r.tags.join(' · '):'')").replace("q.on=q===r","q.on=q===r||r.links?.includes(q.id)||r.tags?.includes(q.id)")
js=js.replace('Inspect a route','Amber means unverified').replace('Choose a wire here or on the model. Use Only to isolate a group.','Select a mockup to highlight the routes that meet it. Use Isolate to trace the group.').replace('Bay views cut away the upper frame. Choose Whole to see the full run.','The amber blocks show the space and handoffs to check. Verify actual devices and pinouts before use.').replace('orient(\'bay\');refresh();','openGroups.add(\'Mockups\');orient(\'bay\');refresh();')
Path('view.js').write_text(js)
mods=Path('../layerbench/web/node_modules')
subprocess.run([str(mods/'.bin/rolldown'),'view.js','--minify','--format','iife','--platform','browser','--file','view.bundle.js'],check=True)
p=(lib/'layout.html').read_text().replace('Wiring inspection','Cable interfaces').replace('<button data-p="bay">Bay</button>','<button data-p="bay">Bay</button><button data-p="junction">Octopus</button><button data-p="side">Side</button>').replace('href="Sources.md"','href="https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/377a17e08cb700dc8c6e80c0"').replace('Wiring guide','Open Onshape').replace('Static CAD · Routing study only','Simplified envelopes · Parked pose')
p=p.replace('__LICENSE__',(mods/'three/LICENSE').read_text()+'\n'+(mods/'fflate/LICENSE').read_text()).replace('__BUNDLE__',Path('view.bundle.js').read_text().replace('</script','<\\/script')).replace('__ROUTES__',json.dumps(rows,separators=(',',':')).replace('<','\\u003c')).replace('__CAD__',base64.b64encode(gzip.compress((lib/'context.slim.json').read_bytes(),compresslevel=5,mtime=0)).decode())
(directory/'Interfaces.html').write_text(p)
shutil.copy2('64 Harness points.csv',directory/'64 Harness points.csv')
with (directory/'Mockup register.csv').open('w',encoding='utf-8-sig')as f:
 w=csv.writer(f);w.writerow(['ID','Representative component','Attached routes','X low','Y low','Z low','X high','Y high','Z high','Status'])
 for k,(n,a,b) in models.items():w.writerow([k,n,' '.join(links[k]),*a,*b,'Unverified hardware or location'])
