from pathlib import Path
w=Path('v81')
dst=Path('../../outputs/R2 250/81 Screwless DownDraft')
s=Path('v77/page').read_text().replace('77 / DownDraft camera retention','81 / Integral camera clip')
s=s[:s.index('<header>')]+"""<header><div><small>Trident R2 250 &nbsp; / &nbsp; Prototype 81</small><h1>DownDraft &nbsp;·&nbsp; Screwless camera clip</h1></div><div class=btns><button data-h=CPAP>CPAP</button><button data-h="Dual 4010">Dual 4010</button></div></header>
<div id=screen><span id=status>Loading the prototype…</span><span id=label></span><span id=hint>Drag to rotate · Scroll or pinch to zoom</span></div>
<div class=tools><div class=btns><button data-m=macro>Clip</button><button data-m=empty>Empty seat</button><button data-m=fit>Fit and release</button><button data-m=nozzle>Nozzle</button><button data-m=front>Front</button><button data-m=rear>Wire exit</button><button data-m=body>One piece</button></div><label>Lift camera<input type=range id=spread min=0 max=100 value=0><output id=num>0%</output></label></div>
<footer><div><h2 id=title></h2><div id=text></div></div><small>5 mm EZON &nbsp; / &nbsp; 35.5° aim</small></footer>
<div id=note>Prototype only. The arms opening is an illustration, not a stress simulation. The actual barrel profile, material and grip still need testing.</div>
"""+s[s.index('<script>'):]
s=s[:s.index('let r,orbit')]+"""let r,orbit,mode='macro',head='CPAP',level=0,dims
const modes={
 macro:[[57,100,8],[0,-18,11],17.5,13,'Two arms, one print','The clip wraps around the black barrel between the LED board and rear collar. There is no screw, strap or separate clip.'],
 empty:[[-51,93,-31],[0,-18,11],17,12,'Open ring','The flared tips guide the neck into the circular seat. A short slot behind the arms lets them flex independently of the faceplate.'],
 fit:[[100,74,-5],[0,-17,15],23,20,'Insert or release','Move the slider left to seat the camera, right to lift it out. Spread the tips just enough to release the barrel. Wires hidden for clarity.'],
 nozzle:[[26,89,-131],[0,-14,11],44,33,'View from below','The camera faces the bead just in front of the tip. The built-in light ring stays uncovered.'],
 front:[[26,-158,6],[0,-14,40],80,95,'Slim front','The faceplate uses its original mounting holes. The camera clip is behind the lower lip.'],
 rear:[[62,95,73],[0,-20,16],33,23,'Lead channel','The wire turns into the right side of the cover. Restrain the jacket separately so it cannot pull on the camera.'],
 body:[[50,93,4],[0,-19,42],73,93,'One red part','The clip and camera seat are continuous with the shell. The fan and original hardware are hidden.']
}
const dir=new V(0,-15,10.7).normalize(),lift=new V(0,dir.z,-dir.y)
"""+s[s.index('function draw()'):]
s=s[:s.index('function show()')]+"""function go(v,a){
 const hold=v==mode&&v=='fit'&&a!==undefined
 mode=v;level=a??(v=='fit'?.76:0)
 const rise=level*8
 const flex=Math.max(0,Math.min(1,1-Math.pow((rise-1.15)/1.13,2)))*.27
 for(let m of all){
  const {n,k}=m.userData
  m.visible=k=='body'||(k=='cam'&&!['body','empty'].includes(v))||(k=='wire'&&['macro','rear','nozzle','front'].includes(v))||(['front','nozzle'].includes(v)&&(k=='shared'||k==head))
  if(k=='cam')m.position.copy(lift).multiplyScalar(rise)
  if(k=='body'){
   const g=m.geometry.getAttribute('position')
   for(const [i,x,f] of m.userData.arms)g.setX(i,x+f*flex)
   g.needsUpdate=true
  }
 }
 const [p,t,w,h,title,desc]=modes[v]
 $('label').textContent=(['front','nozzle'].includes(v)?head+'   /   ':'')+title;$('title').textContent=title;$('text').textContent=desc
 $('spread').value=Math.round(100*level);$('num').textContent=$('spread').value+'%'
 for(let e of document.querySelectorAll('button'))e.classList.toggle('on',e.dataset.m==v||e.dataset.h==head)
 if(v=='fit')$('title').textContent=rise>3.5?'01   /   Align the neck':rise>2.28?'02   /   Lower the camera':rise>.22?'03   /   The jaws spread':'04   /   Seated behind the LEDs'
 if(hold){draw();return}
 dims=[w,h];orbit.target.fromArray(t);cam.position.fromArray(p).add(orbit.target);cam.zoom=1;orbit.update();size();draw()
}
"""+s[s.index('function loadbytes'):]
s=s.replace('[k,n,c,d,v,f]','[k,n,c,v,f]').replace('mesh.userData={n,k,delta:new V(...d)};',"""mesh.userData={n,k,arms:[]}
  if(k=='body'){
   let a=g.getAttribute('position')
   for(let i=0;i<a.count;i++){
    const x=a.getX(i),y=a.getY(i)+16,z=a.getZ(i)-9.8602
    const d=y*dir.y+z*dir.z,h=y*lift.y+z*lift.z
    if(d>1.185&&d<2.44&&h> -2.7&&h<2.2&&Math.abs(x)<3.22){
     const weight=Math.min(1,(h+2.7)/3.62)
     mesh.userData.arms.push([i,x,Math.sign(x)*weight*weight*(3-2*weight)])
    }
   }
  }
  """)
s=s[:s.index(' for(let b of document')]+""" for(let b of document.querySelectorAll('button'))b.onclick=()=>{if(b.dataset.h){head=b.dataset.h;go(mode=='front'?'front':'nozzle')}else go(b.dataset.m)}
 $('spread').oninput=()=>go('fit',+$('spread').value/100)
 window.addEventListener('resize',size);go('macro');$('status').remove()
}
init().catch(e=>{console.error(e);$('status').textContent='Open in a recent WebGL browser.'})
</script></body></html>"""
p=Path('orbit/package')
s=s.replace('v==\'fit\'?.76:0',"v=='fit' ? .76 : 0").replace('The arms opening is an illustration, not a stress simulation.','The clip motion is illustrative.').replace('LICENSE_TEXT',(p/'LICENSE').read_text()).replace('THREE_LIB',(p/'build/three.min.js').read_text()).replace('ORBIT_SOURCE',(p/'examples/jsm/controls/OrbitControls.js').read_text().split("from 'three';")[1].split("export {")[0]).replace('PAYLOAD',(w/'dat').read_text())
(dst/'Open ring.html').write_text(s)
