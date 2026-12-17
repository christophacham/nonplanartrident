from pathlib import Path
s=Path('../cells/shell.html').read_text().replace('Zero-infill bed arms','Four-wall bed arms').replace('R2 · Cellular bed arms','R2 · Four-wall truss arms')
s=s[:s.index('<nav')] + '''<nav aria-label="Inspection view"><button data-mode=K>Assembly</button><button data-mode=long>Long section</button><button data-mode=cross>Rod seats</button><button data-mode=web>Cross-rib</button><button data-mode=layer>Print layers</button></nav>
<section class=grid>
<div class=stagewrap><div class=row><span id=caption>Preparing geometry…</span><div class=actions><button id=metal>Hardware</button><button id=reset>Reset view</button></div></div>
<div id=stage><canvas id=flat width=890 height=320 hidden style="display:none"></canvas><img id=fallback alt="Left truss arm with ball seat and short cap" src="data:image/png;base64,FALLBACK_PNG"></div>
<div id=linebar><label id=legend for=travel>Ball position</label><input id=travel type=range min="-8.25" max="27.97" step=".01" value="0"><output id=pos>0 mm</output></div></div>
<aside><h2>Inside the arm</h2><p id=note></p>
<div class=stat><span>Material</span><strong>ASA</strong></div>
<div class=stat><span>Wall loops</span><strong>4</strong></div>
<div class=stat><span>Layer height</span><strong>0.20 mm</strong></div>
<div class=stat><span>Line width</span><strong>0.40 mm</strong></div>
<div class=stat><span>Sparse infill</span><strong>0%</strong></div>
<div class=stat><span>All three arms</span><strong>243.6 g</strong></div>
<small>H2S · 10 h 14 min estimated. Supports off. Check the horizontal screw recesses in Preview before printing.</small></aside></section>
<footer><b>Drag to orbit, scroll to zoom.</b> Select Print layers to scrub the exported plate. The three-dimensional cuts show the CAD envelope. The layer view reconstructs deposited paths at 0.20 mm resolution without the brim.<br><b>Fit prototype.</b> The ball seats are open. Keep the bed independently supported during cold checks. Load capacity and heat resistance remain untested.</footer>
''' +s[s.index('</main>'):]
s=s.replace('#pos{','#flat{background:#e8edf0;cursor:default;padding:2%}#pos{')
Path('shell.html').write_text(s)
v=Path('../cells/viewer.js').read_text()
v=v[:v.index('const OPTIONS=')]+v[v.index('const bytes='):]
v=v[:v.index('let mode=')]+"""let mode='K',arm=0,hardware=true
const cfg={
K:['Assembly','The diagonal braces sit inside a tapered shell. Slide the ball through the measured travel of each holder. The cap retains the guides and magnet.'],
long:['Long section','Four arched braces join the lower walls. The web under the inward ball position is thicker and has a smaller arch.'],
cross:['Guide section','The upper cells guide the walls toward the two rail seats. The lower opening retains a continuous floor.'],
web:['Cross-rib','A cross-section through the inner brace shows its central arch and the two side cells.'],
layer:['Print layers','Dark areas trace filament from the sliced H2S project. The enclosed spaces remain empty. Use the slider to see the diagonals inside the mount.']
}
const flat=id('flat'),layerCache={},range=id('travel')
function reset(){
 const k=arm===2?2:0,sy=arm===1?1:-1,cut=mode==='cross'||mode==='web'
 let center=new T.Box3().setFromObject(main).getCenter(new T.Vector3())
 camera.zoom=1
 const dir=mode==='long'?new T.Vector3(73,sy*400,95):cut?new T.Vector3(390,sy*174,93):new T.Vector3(221,sy*380,208)
 camera.position.copy(center).add(dir)
 orbit.target.copy(center);orbit.update()
 let a=stage.clientWidth/stage.clientHeight,h=Math.max((cut?126:k===2?210:181)/a,cut?86:109)
 camera.left=-a*h/2;camera.right=a*h/2;camera.top=h/2;camera.bottom=-h/2
 camera.updateProjectionMatrix();draw()
}
function paint(){
 const key='mask'+arm
 if(!layerCache[key])layerCache[key]=bytes(data[key])
 const bits=layerCache[key],z=Number(range.value)-1,start=z*890*320
 const ctx=flat.getContext('2d'),im=ctx.createImageData(890,320)
 for(let i=0;i<890*320;i++){
  const bit=start+i,ink=bits[bit>>3]&(1<<(bit&7))
  const j=i*4;im.data[j]=ink?42:247;im.data[j+1]=ink?53:249;im.data[j+2]=ink?64:250;im.data[j+3]=255
 }
 ctx.putImageData(im,0,0);id('legend').textContent='Layer '+(z+1)+' of '+range.max
 id('pos').textContent=((z+1)*.2).toFixed(1)+' mm'
}
function shift(){
 if(mode==='layer'){paint();return}
 ball.position.x=Number(range.value);id('pos').textContent=ball.position.x.toFixed(1)+' mm';draw()
}
function load(){
 const k=arm===2?2:0,layer=mode==='layer',cross=mode==='cross'
 const before=Number(range.value)
 const wasLayer=range.max>100
 id('note').textContent=cfg[mode][1];id('caption').textContent=['Front left','Front right','Rear'][arm]+'  /  '+cfg[mode][0]
 all('[data-mode]').forEach(b=>b.setAttribute('aria-pressed',b.dataset.mode===mode))
 all('[data-arm]').forEach(b=>b.setAttribute('aria-pressed',Number(b.dataset.arm)===arm))
 id('metal').disabled=mode!=='K'&&!cross;id('metal').setAttribute('aria-pressed',hardware&&!id('metal').disabled)
 flat.style.display=layer?'block':'none';renderer.domElement.style.display=layer?'none':'block'
 range.disabled=!layer&&(mode!=='K'||!hardware)
 if(layer){range.min=1;range.max=k?223:215;range.step=1;range.value=wasLayer?before:69;paint();return}
 main.clear();main.scale.y=arm===1?-1:1
 show(mode+k,mode==='K'?0x383e44:0x555d66)
 if(hardware&&(cross||mode==='K')){
  for(let i of [1,2,3,4,5,7,9,11,13,15,17,18,19,20,21,22,23,24,25,26,27,28,29,30]){
   if(cross&&i>3)continue
   show(cross?'track'+i:'obj'+k+'_'+i,i<3?0xa9b6bd:i===3?0x417784:i===4?0xe01619:i===21?0x778592:i===30?0xb97530:0x191e24)
  }
  main.add(ball)
 }
 range.min=k?-11.38:-8.25;range.max=k?27.46:27.97;range.step=.01;range.value=(range.disabled||wasLayer)?0:before
 id('legend').textContent=range.disabled?'Fixed section':'Ball position';shift();reset()
}
range.oninput=shift
all('[data-mode]').forEach(e=>e.onclick=()=>{mode=e.dataset.mode;hardware=true;load()})
all('[data-arm]').forEach(e=>e.onclick=()=>{arm=Number(e.dataset.arm);load()})
id('metal').onclick=()=>{hardware=!hardware;load()}
id('reset').onclick=()=>{range.value=mode==='layer'?69:0;shift();reset()}
""" +v[v.index('const resize='):]
Path('viewer.js').write_text(v)
p=Path('../cells/bundle.py').read_text().replace("['y','T','H','V','cross','web']","['K','long','cross','web']").replace("pack(f'half{j}')","pack(f'track{j}')").replace("b=enc(gzip.","""for k in [0,1,2]:
 grid=np.load('K_pkg'+str(k)+'_mat.npy',mmap_mode='r')
 mask=np.packbits(grid[:223 if k==2 else 215,::-1,:]>66,bitorder='little')
 collection['mask'+str(k)]=enc(mask.tobytes())
b=enc(gzip.""").replace('kit/Front','kitK/Front').replace('kit/Compare arms.html','kitK/Inspect arms.html')
Path('bundle.py').write_text(p)
p=Path('../cells/test.cjs').read_text().replace('kit/Compare arms.html','kitK/Inspect arms.html').replace("await p.click('#cut');await p.screenshot({path:'section.png'});await p.click('#cut')","").replace("await p.click('#web');await p.click('#web');","").replace("['y','L','T','H','V']","['K','cross','web','long','layer']").replace("await p.locator('#grams').innerText()","await p.locator('#pos').innerText()").replace("await p.locator('#travel').focus();","await p.screenshot({path:'layers.png'});await p.locator('#travel').focus();")
Path('test.cjs').write_text(p)
