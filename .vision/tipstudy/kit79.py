from rend79 import *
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
   add(k,n,m,cols.get(n,'546579'),[0]*3)
 for n,m in camera.items():add('camera' if n in module else 'wire',n,m,cols.get(n,'343c46'),8*U if n in module else [0]*3)
 for n,m in ms.items():
  h=4.8 if 'heat' in n else 24 if 'BHCS' in n else 16 if 'Bridge' in n else 13 if 'pad' in n else 0
  add('kit',n,m,cols[n],h*U)
 for n,m in section79().items():add('cut',n,m,cols[n],[0]*3)
 return enc(gzip.compress(json.dumps(rows).encode(),compresslevel=4))
def html():
 raw=data()
 s=Path('v77/page').read_text()
 s=s[:s.index('<header>')]+"""<header><div><small>TRIDENT R2 250 &nbsp; / &nbsp; 79</small><h1>One-screw camera cover</h1></div><div class=btns><button data-h=CPAP>CPAP</button><button data-h="Dual 4010">Dual 4010</button></div></header>
<div id=screen><span id=status>Loading the assembly…</span><span id=label></span><span id=hint>Drag to rotate · Scroll or pinch to zoom</span></div>
<div class=tools><div class=btns><button data-m=front>Front</button><button data-m=lens>Lens and tip</button><button data-m=back>Inside</button><button data-m=expl>Fit the strap</button><button data-m=cut>Section</button><button data-m=print>Single print</button><button data-m=run>NC76</button></div><label>Withdraw<input type=range id=spread min=0 max=100 value=0><output id=num>0%</output></label></div>
<footer><div><h2 id=title></h2><div id=text></div></div><small>5 mm EZON &nbsp; / &nbsp; 35.5° aim</small></footer>
<div id=note>Prototype · Cover off for assembly · Slider shows a rigid path, with no pad compression or elastic behaviour simulated.</div>
"""+s[s.index('<script>'):]
 s=s[:s.index('let r,orbit')]+"""let r,orbit,mode='back',head='CPAP',level=0,dims
const modes={
 front:[[37,-167,16],[0,-14,40],88,91,'Front','The exterior and fan position stay the same as version 78. Only the camera retainer changes.'],
 lens:[[28,83,-138],[0,-16,12],47,36,'Nozzle side','The six LEDs remain exposed. The optical axis points 1 mm ahead of the nozzle at a 0.2 mm gap.'],
 back:[[38,120,26],[1,-19,17],40,28,'Inside the cover','One standard M3 button head on the left of the printer secures the strip. Its plain end slides into the red pocket on the right.'],
 expl:[[28,112,8],[0,-15,16],39,34,'Strap installation','Move the slider left to install. Slide the plain end under the arch, then lower the screw end. The pad is shown in its seated shape.'],
 cut:[[0,81.41,-58.072],[0,-18.32,11.515],29,19,'Bridge section','The teal pad holds the barrel in the V-seat. The roof on the left of this view captures the plain end. Verify the pad still grips when the slot clearance is taken up.'],
 print:[[40,91,16],[0,-19,43],80,88,'Single printed part','This installed envelope shows the seat after heat-setting. Use the separate print master with 4.6 mm pilot bores for fabrication.'],
 run:[[105,-168,182],[-73,139,96],385,331,'Camera USB lead','The independent USB lead runs beside the SHT36 harness to the rear handoff. Its routing is shown at the centred pose.']
}
"""+s[s.index('function draw()'):]
 s=s[:s.index('function show()')]+"""function go(v,a){
 const keep=v==mode&&v=='expl'&&a!==undefined
 mode=v;level=a??(v=='expl' ? .65 : 0)
 const stage=(a,b)=>Math.min(1,Math.max(0,(level-a)/(b-a))),tilt=stage(.28,.48),slide=stage(.48,.78),lift=stage(.78,1)
 const D=new V(0,-15,10.7).normalize(),U=new V(0,D.z,-D.y),pivot=new V(8.5,-16,9.8602).addScaledVector(U,3.11).addScaledVector(D,4.15)
 for(let m of all){
  const {n,k,delta}=m.userData
  m.visible=v=='cut'?k=='cut':v=='print'?n=='Cover':k=='kit'||k=='camera'||(k=='wire'&&true)||(['front','lens'].includes(v)&&(k=='shared'||k==head))
  m.quaternion.identity();m.position.set(0,0,0)
  if(v=='expl'&&n.includes('BHCS')){m.position.addScaledVector(U,stage(0,.28)*11);if(level>.28)m.visible=false}
  if(v=='expl'&&(n.includes('Bridge')||n.includes('pad'))){
   m.quaternion.setFromAxisAngle(D,-6.4*Math.PI/180*tilt)
   m.position.copy(pivot).sub(pivot.clone().applyQuaternion(m.quaternion)).addScaledVector(U,.045*tilt+8*lift)
   m.position.x-=3.6*slide
  }
 }
 const [p,t,w,h,title,desc]=modes[v]
 $('label').textContent=(['front','lens'].includes(v)?head+'   /   ':'')+title;$('title').textContent=title;$('text').textContent=desc
 $('spread').value=Math.round(100*level);$('num').textContent=$('spread').value+'%'
 for(let e of document.querySelectorAll('button'))e.classList.toggle('on',e.dataset.m==v||e.dataset.h==head)
 if(v=='expl'){
   $('title').textContent=level<.28?'1 · Release the screw':level<.48?'2 · Lift the screw end':level<.78?'3 · Slide out of the pocket':'4 · Lift off the strap'
   $('text').textContent='Move right to remove and left to install. The screw is shown moving axially. Remove it fully before lifting the strap.'
  }
  if(keep){draw();return}
  dims=[w,h];orbit.target.fromArray(t);cam.position.fromArray(p).add(orbit.target);cam.zoom=1;orbit.update();size();draw()
}
"""+s[s.index('function loadbytes'):]
 s=s[:s.index(' for(let b of document')]+""" for(let b of document.querySelectorAll('button'))b.onclick=()=>{if(b.dataset.h){head=b.dataset.h;go(mode=='lens'?'lens':'front')}else go(b.dataset.m)}
 $('spread').oninput=()=>go('expl',+$('spread').value/100)
 window.addEventListener('resize',size);go('back');$('status').remove()
}
init().catch(e=>{console.error(e);$('status').textContent='Open in a recent WebGL browser.'})
</script></body></html>"""
 p=Path('orbit/package')
 s=s.replace('77 / DownDraft camera retention','79 / DownDraft M3').replace('LICENSE_TEXT',(p/'LICENSE').read_text()).replace('THREE_LIB',(p/'build/three.min.js').read_text()).replace('ORBIT_SOURCE',(p/'examples/jsm/controls/OrbitControls.js').read_text().split("from 'three';")[1].split("export {")[0]).replace('PAYLOAD',raw)
 (dst/'Inspect 79.html').write_text(s)
if __name__=='__main__':html()
