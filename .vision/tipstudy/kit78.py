from render78 import *
import gzip,base64,json
def enc(a):return base64.b64encode(a if isinstance(a,bytes)else a.tobytes()).decode()
def data():
 rows=[]
 def add(k,n,m,c,delta):
  if n.startswith('Flex')and len(m.faces)>3000:m=tm.Trimesh(m.vertices,m.faces).simplify_quadric_decimation(face_count=2900)
  if n in ['33','34','31_55']and len(m.faces)>45000:m=tm.Trimesh(m.vertices,m.faces).simplify_quadric_decimation(face_count=40000)
  rows.append([k,n,c,list(map(float,delta)),enc(m.vertices.astype('<f')),enc(m.faces.astype('<I'))])
 for n,m in (fixed|air|fan).items():
  if n in ['31_0','31_1','31_2','31_6','31_3','31_7','31_54','31_55','31_26','31_4','31_5','31_8','35_0','35_1','33','34','32_1','32_2','32_3','32_4']:
   k='shared'if n in fixed else 'CPAP' if n in air else 'Dual 4010'
   add(k,n,m,cols.get(n,'546578'),[0]*3)
 for n,m in camera.items():add('camera' if n in module else 'wire',n,m,cols.get(n,'343c46'),8*U if n in module else [0]*3)
 for n,m in ms.items():
  h=4.8 if 'heat' in n else 24 if 'BHCS' in n else 16 if 'Bridge' in n else 13 if 'pad' in n else 0
  add('kit',n,m,cols[n],h*U)
 for n,m in section78().items():add('cut',n,m,cols[n],[0]*3)
 return enc(gzip.compress(json.dumps(rows).encode(),compresslevel=4))
def html():
 raw=data()
 s=Path('v77/page').read_text()
 s=s[:s.index('<header>')]+"""<header><div><small>TRIDENT R2 250 &nbsp; / &nbsp; 78</small><h1>DownDraft &nbsp;·&nbsp; M3 camera cover</h1></div><div class=btns><button data-h=CPAP>CPAP</button><button data-h="Dual 4010">Dual 4010</button></div></header>
<div id=screen><span id=status>Loading the assembly…</span><span id=label></span><span id=hint>Drag to rotate · Scroll or pinch to zoom</span></div>
<div class=tools><div class=btns><button data-m=front>Front</button><button data-m=lens>Lens and tip</button><button data-m=back>Inside</button><button data-m=expl>Explode</button><button data-m=cut>Section</button><button data-m=print>Single print</button><button data-m=run>NC76</button></div><label>Separate<input type=range id=spread min=0 max=100 value=0><output id=num>0%</output></label></div>
<footer><div><h2 id=title></h2><div id=text></div></div><small>5 mm EZON &nbsp; / &nbsp; 35.5° tilt</small></footer>
<div id=note>Centred CAD study. Upper toolhead parts omitted. Print the STL with undersized insert pilots. The exploded slider shows part separation only.</div>
"""+s[s.index('<script>'):]
 s=s[:s.index('let r,orbit')]+"""let r,orbit,mode='front',head='CPAP',level=0,dims
const modes={
 front:[[37,-167,16],[0,-14,40],88,91,'Front','One red print forms the tapered fascia, fan housing and lower camera seat. The original front mounting screws stay accessible.'],
 lens:[[28,83,-138],[0,-16,12],47,36,'Nozzle side','The six LEDs remain exposed. The optical axis points 1 mm ahead of the nozzle at a 0.2 mm gap.'],
 back:[[38,120,26],[1,-19,17],40,28,'Inside the cover','The screws pass through the stainless bridge and into two M3 heat-sets. The lead leaves the side channel.'],
 expl:[[87,130,-6],[0,-10,21],53,45,'Assembly','Install the M3 heat-sets first. Lay in the prewired camera and route its lead, then seat the pad and bridge. Assemble with the cover removed.'],
 cut:[[0,81.41,-58.072],[0,-18.32,11.515],26,16,'Bridge section','The teal pad locates the barrel in the V-seat. The metal strip rests on the red shoulders. Select pad thickness after measuring the real parts.'],
 print:[[40,91,16],[0,-19,43],80,88,'Single printed part','This installed envelope shows the seat after heat-setting. Use the separate print master with 4.6 mm pilot bores for fabrication.'],
 run:[[105,-168,182],[-73,139,96],385,331,'Camera USB lead','The independent USB lead runs beside the SHT36 harness to the rear handoff. Its routing is shown at the centred pose.']
}
"""+s[s.index('function draw()'):]
 s=s[:s.index('function show()')]+"""function go(v,a){
 mode=v;level=a??(v=='expl'?1:0)
 for(let m of all){
  const {n,k,delta}=m.userData
  m.visible=v=='cut'?k=='cut':v=='print'?n=='Cover':k=='kit'||k=='camera'||(k=='wire'&&v!='expl')||(['front','lens'].includes(v)&&(k=='shared'||k==head))
  m.position.copy(delta).multiplyScalar(level)
 }
 const [p,t,w,h,title,desc]=modes[v]
 $('label').textContent=(['front','lens'].includes(v)?head+'   /   ':'')+title;$('title').textContent=title;$('text').textContent=desc
 $('spread').value=Math.round(100*level);$('num').textContent=$('spread').value+'%'
 for(let e of document.querySelectorAll('button'))e.classList.toggle('on',e.dataset.m==v||e.dataset.h==head)
 dims=[w,h];orbit.target.fromArray(t);cam.position.fromArray(p).add(orbit.target);cam.zoom=1;orbit.update();size();draw()
}
"""+s[s.index('function loadbytes'):]
 s=s[:s.index(' for(let b of document')]+""" for(let b of document.querySelectorAll('button'))b.onclick=()=>{if(b.dataset.h){head=b.dataset.h;go(mode=='lens'?'lens':'front')}else go(b.dataset.m)}
 $('spread').oninput=()=>go('expl',+$('spread').value/100)
 window.addEventListener('resize',size);go('front');$('status').remove()
}
init().catch(e=>{console.error(e);$('status').textContent='Open in a recent WebGL browser.'})
</script></body></html>"""
 p=Path('orbit/package')
 s=s.replace('77 / DownDraft camera retention','78 / DownDraft M3').replace('LICENSE_TEXT',(p/'LICENSE').read_text()).replace('THREE_LIB',(p/'build/three.min.js').read_text()).replace('ORBIT_SOURCE',(p/'examples/jsm/controls/OrbitControls.js').read_text().split("from 'three';")[1].split("export {")[0]).replace('PAYLOAD',raw)
 (dst/'Inspect 78.html').write_text(s)
if __name__=='__main__':html()
