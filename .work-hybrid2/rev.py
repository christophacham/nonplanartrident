from pathlib import Path
p=Path('layout.html')
s=p.read_text().replace('Bed lift comparison','Radial lift · Hybrid V2').replace('Current magnetic lift','Twin shafts').replace('Open seat &nbsp;·&nbsp; Ø12 mm ball','V1 &nbsp;·&nbsp; End bridge and two bushings').replace('Existing magnetic bed lift','V1 with two shafts').replace('Magnetic preload','Removable bridge').replace('2 × Ø3 mm guides per arm','2 × Ø6 × 80 mm').replace('Captive hybrid','One-piece arm').replace('Bolted socket &nbsp;·&nbsp; Ø16 mm ball','V2 &nbsp;·&nbsp; Rail and top clamp').replace('Mechanical capture','Integral stops').replace('2 × Ø6 mm shafts per arm','MGN12C · 100 mm rail')
s=s.replace('<button class="line" aria-pressed="false" id="section">','<button id="build" aria-pressed="false">V2 assembly</button><button class="line" aria-pressed="false" id="section">')
s=s.replace('<section id="motion">','''<section id="guide" hidden>
<div id="steps" class="buttons"><button data-step="1">1 · Arm</button><button data-step="2">2 · Rail</button><button data-step="3">3 · Ball</button><button data-step="4">4 · Clamp</button><button data-step="5">5 · Check</button></div>
<p id="instruction" aria-live="polite"></p>
</section>
<section id="motion">''')
s=s.replace('</style>','''#guide{padding:15px 20px;background:white;border:1px solid var(--rule);border-top:0;border-radius:0 0 12px 12px}
#instruction{margin-top:12px;max-width:92ch;color:#2b4350}
body.build .scene{height:clamp(360px,34vw,510px)}
#build{border-color:#008983;color:#006e66}#build[aria-pressed=true]{background:var(--teal);color:white}
body.build .meta,body.build #section{display:none}
#motion[hidden],#guide[hidden]{display:none}
</style>''')
p.write_text(s)
p=Path('view.js')
s=p.read_text().replace('let idx=0','let build=false,step=4;let idx=0').replace("alt=idx<0?-1.02:(cut?.15:.47);","alt=idx<0?-1.02:(cut?.15:build?.30:.49);")
s=s.replace("for(let n=0;n<2;n++)if(!variant||variant===n+1){","for(let n=0;n<2;n++)if(n===0||variant!==1){").replace('panels[n].items.push({obj,k,move,section,group})','panels[n].items.push({obj,k,move,section,group,variant,n})')
s=s.replace('function render(){','''function guideStage(name){
 if(name.startsWith('HIWIN')||name.startsWith('Rail M3'))return 2;
 if(name.startsWith('Clamp')||name.startsWith('Top clamp'))return 4;
 if(/Shoe|RS 144|Wurth|Spacer|flat point/.test(name))return 3;
 return 1;
}
function offsetFor(name) {
 if(name.startsWith('HIWIN'))return 34;
 if(name.startsWith('Rail M3'))return 51;
 if(name.startsWith('Shoe'))return 62;
 if(name.startsWith('Top clamp'))return 107;
 if(name.startsWith('Clamp'))return 135;
 return guideStage(name)===3?79:0;
}
const instructions=[
 'Use a cold, supported station. Check the one-piece arm on a flat surface. Seat four M3 inserts flush under the track. Confirm the rail pad is flat and clean.',
 'Place the 100 mm rail and short carriage from above. Keep the block on the rail. Move it toward the arm root to expose the two tip screws, then toward the tip for the other two. Use four M3 × 8 screws. Check for drag after tightening.',
 'Check the Ø16 mm ball and M5 thread first. Fit the M5 × 30 stud, 8 mm sleeve and 10 mm hex spacer. Confirm 25 mm from ball center to mounting face. Place the lower seat on the carriage and insert the ball from above.',
 'Pass the clamp over the hex spacer. Seat its flat face against the lower shoe. Fit four M3 × 20 screws through both parts into the carriage. Check thread depth and swivel before fitting the bed.',
 'Move the isolated slide slowly by hand. Confirm the shoe meets both molded stops before the carriage can run off the rail. Check for binding and play with the stud tilted. Align the three M5 connections under an independently supported T-frame.'
];
function assemblyMode(value){
 build=value;cut=false;if(idx<0&&build)idx=0;
 document.body.classList.toggle('build',build);el('motion').hidden=build;el('guide').hidden=!build;
 el('build').textContent=build?'Back to comparison':'V2 assembly';el('build').setAttribute('aria-pressed',build);
 el('ca').setAttribute('aria-label',build?'Exploded view of the V2 radial arm':'V1 with two shafts');
 const titles=build?['Exploded view','Assembly sequence']:['Twin shafts','One-piece arm'];
 const subs=build?['V2 · Separated for inspection','V2 · Level station']:['V1 · End bridge and two bushings','V2 · Rail and top clamp'];
 for(const [i,b] of $('.sideheader').entries()){
 b.querySelector('h2').textContent=titles[i];b.querySelector('p').textContent=subs[i];}
 reset();refresh();
}
function render(){''')
s=s.replace('m=pose(t*deg,h*deg);','m=pose(build?0:t*deg,h*deg);')
a=s.index(' for(const {canvas,camera,renderer')
s=s[:a]+''' for(const panel of panels)for(const {obj,k,move,section,variant,n} of panel.items){
   obj.visible=(idx<0||k===idx)&&(section===0||section===(cut?2:1))&&(!variant||variant===(build?2:n+1));
   if(build&&n===1&&guideStage(obj.name)>step)obj.visible=false;
   if(!obj.visible)continue;
   obj.matrix.copy(move==='bed'||move==='stud'?m.bed:move==='slide'?slides[k]:matrix[k]);
   if(build&&n===0)obj.matrix.elements[14]+=offsetFor(obj.name);
   obj.matrixWorldNeedsUpdate=true;
 }
 '''+s[a:]
s=s.replace('for(const panel of panels)for(const {obj,k,move,section} of panel.items){','for(const panel of panels)for(const {obj,k,move,section} of panel.items){')
s=s.replace('if((idx>=0&&idx!==k)||(section!==0&&section!==(cut?2:1)))continue;', 'if(!obj.visible)continue;')
s=s.replace("const bounds=obj.geometry.boundingBox, loc=move==='bed'||move==='stud'?m.bed:move==='slide'?slides[k]:matrix[k];","const bounds=obj.geometry.boundingBox,loc=obj.matrix;")
a=s.index("  for(const {obj,k,move,section,group} of items){")
b=s.index('  renderer.render(scene,camera);',a)
s=s[:a]+s[b:]
s=s.replace(" el('t').textContent", """ if(build){
  for(const b of $('[data-step]'))b.setAttribute('aria-pressed',+b.dataset.step===step);
  el('instruction').textContent=instructions[step-1];
 }
 el('t').textContent""").replace('The gold ball stays under the teal lip.','Both collars retain the ball.').replace("idx=+b.dataset.k;if(idx<0)cut=false;", "idx=+b.dataset.k;if(idx<0){cut=false;if(build)assemblyMode(false);}")
s=s.replace(" el('section').onclick=", """ el('build').onclick=()=>assemblyMode(!build);
 for(const b of $('[data-step]'))b.onclick=()=>{step=+b.dataset.step;refresh()};
 el('section').onclick=""")
s=s.replace('for(const {canvas,camera,renderer,scene,items} of panels){','for(const {canvas,camera,renderer,scene,items} of panels){').replace('for(const panel of panels)for(const {obj,k,move,section} of panel.items){','for(const panel of panels)for(const {obj,k,move,section} of panel.items){\n    if(build&&panel.scene!==scene)continue;')
s=s.replace("el('section').setAttribute('aria-pressed',cut);","el('section').setAttribute('aria-pressed',cut);")
p.write_text(s)
p=Path('viewer.py');p.write_text(p.read_text().replace('Compare lifts.html','Explore Hybrid V2.html'))
