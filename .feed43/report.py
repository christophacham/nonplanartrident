from pathlib import Path
import csv,json,numpy as np
z=np.load('poses.npz')
with open('Travel.csv')as f:d=list(csv.reader(f))
extra=np.loadtxt('ext.csv',delimiter=',')
d[0]+= ['Moving PTFE to upper harness 65','Moving PTFE to gantry']
for row,g in zip(d[1:],extra):row+=list(g.round(3))
with open('Fit data.csv','w')as f:csv.writer(f).writerows(d)
p=np.asarray(d[1:],dtype=float)
points=[a[:,np.linspace(0,a.shape[1]-1,128).round().astype(int),:].round(1).tolist()for a in [z['p'],z['h'],z['c']]]
print('worst:')
for i in [4,5,7,8,9,10,11,12,13,16,17]:
 k=p[:,i].argmin() if i!=5 else p[:,i].argmax();print(d[0][i], p[k,1:3],p[k,i])
html="""<!doctype html><html lang=en><meta charset=utf-8><meta name=viewport content="width=device-width,initial-scale=1"><title>Trident • filament path</title>
<style>
*{box-sizing:border-box}body{background:#f1f4f6;color:#152c39;margin:0;font-family:system-ui,sans-serif;line-height:1.45}
main{max-width:1160px;margin:auto;padding:3vw}header,.row,.legend{display:flex;align-items:center;justify-content:space-between;gap:12px;flex-wrap:wrap}
h1{font-size:clamp(26px,4vw,42px);letter-spacing:-.045em;margin:7px 0 0;font-weight:660}small,.sub{color:#566976}small{font-size:13px;letter-spacing:.09em;font-weight:650;text-transform:uppercase}
a{color:#076b69}article{background:white;border:1px solid #dbe2e7;border-radius:16px;padding:20px}section{display:grid;grid-template-columns:1.5fr 1fr;gap:18px;margin:24px 0}
canvas{width:100%;display:block}button{font:inherit;cursor:pointer;border:1px solid #c7d4dc;color:#163140;background:white;border-radius:7px;padding:7px 12px}
button:hover,button:focus{background:#cdeeea}button.selected{background:#007974;color:white;border-color:#007974}
h2{font-size:20px;margin:0;font-weight:630}#grid{display:grid;grid-template-columns:repeat(11,1fr);gap:4px;max-width:335px;margin:9px auto}
#grid button{aspect-ratio:1;min-width:0;padding:0;line-height:1;font-size:17px;border-radius:4px}#grid button:not(.selected){background:#e8f1f1;border-color:#d5e6e5}#grid button:hover{outline:2px solid teal}
.legend {font-size:13px;justify-content:center;gap:20px}i{display:inline-block;width:22px;height:6px;border-radius:3px;vertical-align:middle;margin-right:6px}
b{font-variant-numeric:tabular-nums}dl{margin:4px 0 0}dl div{display:flex;justify-content:space-between;gap:12px;border-bottom:1px solid #e1e7ea;padding:8px 0}dd{font-weight:650;margin:0;font-variant-numeric:tabular-nums}p{font-size:15px;margin:10px 0}
@media(max-width:760px){section{grid-template-columns:1fr}article{padding:14px}}
</style>
<main><header><div><small>Trident R2   /   250 mm   •   feed 43</small><h1>Filament path and clearances</h1></div><a href="https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/e1fc7d536dc0dd2fdafa8b66">Open Trident Main ↗</a></header>
<section><article><div class=row><h2 id=loc></h2><button id=home>Saved CAD pose</button></div>
<canvas id=plan width=1000 height=1000 aria-label="Overhead view, rear at top"></canvas>
<div class=legend><span><i style="background:#008985"></i>PTFE</span><span><i style="background:#adb9c4"></i>CPAP</span><span><i style="background:#203849"></i>Umbilical</span></div>
<canvas id=side width=1000 height=285 aria-label="Side view of height below top"></canvas>
</article>
<article><h2>Choose a bed position</h2><p class=sub>25 mm steps with the rear at the top. The red dot marks the smallest lid gap.</p><div id=grid></div>
<div class=row><small>Front left</small><small>Front right</small></div><br>
<h2>PTFE clearance</h2><dl id=stats></dl>
<p class=sub>The top reference is the lower face of a hypothetical flush lid. The installed CAD represents the open printer.</p>
</article></section>
<article><h2>How to use these checks</h2><p>Each point is a separately fitted shape for the flexible runs. Lines that cross in the plan view can be separated in height. Measurements use the 3D paths and include tube radii. The closest modeled approach to a flush lid is under 1 mm.</p>
<p>Test the complete routing by hand before trimming. Keep the tube free beside the hose and let the umbilical slide in its saddles. These positions do not establish a continuous sweep, cable strain, physical bending resistance or clearance for the whole printer. The front-left cutter keepout still applies.</p></article></main>
<script>
const rows=ROWS, data=CURVES, el=id=>document.getElementById(id),grid=el('grid'),btn=[],minlid=rows.indexOf(rows.reduce((a,b)=>a[5]>b[5]?a:b));
for(let y=10;y>=0;y--)for(let x=0;x<=10;x++){let k=11*x+y+1,b=document.createElement('button');b.title='X '+x*25+'   Y '+y*25;b.setAttribute('aria-label',b.title);if(k===minlid){b.textContent='•';b.style.color='#c21a2e'}b.onclick=()=>select(k);grid.append(b);btn[k]=b}
el('home').onclick=()=>select(0);
function draw(n,side){let c=el(side?'side':'plan'),g=c.getContext('2d');g.clearRect(0,0,c.width,c.height);g.lineCap='round';g.lineJoin='round';g.font='24px system-ui';g.fillStyle='#697786';
const tr=p=>side?[30+p[1]*2.26,40+(-20-p[2])*1.42]:[50+(400+p[0])*2.22,50+(400-p[1])*2.22];
function path(a,col,w){g.beginPath();a.forEach((p,i)=>{const [x,y]=tr(p);if(i)g.lineTo(x,y);else g.moveTo(x,y)});g.strokeStyle=col;g.lineWidth=w;g.stroke()}
if(side){g.fillText('FRONT',30,269);g.fillText('REAR',855,269);g.fillText('Flush lid plane',390,31);path([[0,0,-20],[0,409,-20]],'#d05059',2)}
else{g.strokeStyle='#344754';g.lineWidth=32;g.strokeRect(70,70,828,828);g.fillText('REAR INLET',420,36);g.fillText('FRONT',440,959);g.fillStyle='#e9eff2';g.fillRect(...tr([-320,280.8,0]),555,555);
const pos=tr(data[0][n][0]);g.fillStyle='#be2131';g.beginPath();g.arc(...pos,27,0,Math.PI*2);g.fill()}
for(const [j,col,w] of [[1,'#9facb6',19],[2,'#203849',6],[0,'white',6.6],[0,'#008985',4]])path(data[j][n],col*w?col:col,w*(side?1.42:2.22))}
function select(n){let r=rows[n];btn.forEach((b,k)=>b.classList.toggle('selected',k===n));el('home').classList.toggle('selected',n===0);
el('loc').textContent=n?'X '+r[1]+'   /   Y '+r[2]+' mm':'Installed position';
let stats=[['CPAP hose',r[7]],['Umbilical',r[8]],['Saddles',Math.min(...r.slice(11,14))],['Upper frame and dock',r[10]],['Head above collet',r[9]],['Flush lid',-22-r[5]],['Tightest bend radius',r[4]]];
el('stats').innerHTML=stats.map(([label,x])=>'<div><dt>'+label+'</dt><dd>'+x.toFixed(2)+' mm</dd></div>').join('');draw(n,false);draw(n,true)}
select(0);
</script></html>"""
Path('Travel.html').write_text(html.replace('col*w?col:col','col').replace('ROWS',json.dumps(p.tolist(),separators=(',',':'))).replace('CURVES',json.dumps(points,separators=(',',':'))))
