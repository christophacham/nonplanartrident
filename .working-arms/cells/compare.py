from pathlib import Path
p=Path('../shell.html').read_text().replace('Bed arm comparison','Zero-infill bed arms').replace('R2 · Bed arm study','R2 · Cellular bed arms')
p=p[:p.index('<button data-mode')] + '''<button data-mode=V>Reinforced</button><button data-mode=L>Light</button><button data-mode=T>Triangle ribs</button><button data-mode=H>Hex ribs</button><button data-mode=y>40% reference</button>''' + p[p.index('</nav>'):]
p=p.replace('<button id=cut>Section</button>','<button id=cut>Section</button><button id=web>Cross-rib</button>')
p=p.replace('<span>Rod length</span><strong id=rods></strong>', '<span>Sparse infill</span><strong id=rods></strong>')
p=p[:p.index('<small>Bambu')] + '''<div class=stat><span>Vertical flex</span><strong id=flex></strong></div><div class=stat><span>Twist response</span><strong id=twist></strong></div>
<small>Estimates for all three arms in ASA on an H2S. Flex and twist compare the selected arm at the +28 mm test station. The 40% reference is 100%. Lower is stiffer. These are model results.</small>''' + p[p.index('</aside>'):]
p=p.replace('Use Section on the compact box to inspect its tunnel.','Use Section and Cross-rib to inspect the internal geometry. Reinforced and Light share the same CAD with different wall settings.').replace('The right front mirrors the left.','The right front mirrors the left. The section shows CAD boundaries. Actual shell thickness depends on the profile.')
p=p.replace('min-height:355px','min-height:385px').replace('min-height:105px','min-height:116px').replace('padding:12px 0','padding:9px 0')
Path('shell.html').write_text(p)
p=Path('../viewer.js').read_text()
p=p[:p.index('const OPTIONS=')]+"""const OPTIONS={
V:['Reinforced',206.42,'0%','The preferred bench prototype. Nine walls at the carriage, six at the inner guide seat and three on the span. Local reinforcement keeps the main bending response close to the 40% reference.',[95,98],[108,113]],
L:['Light',178.33,'0%','Identical CAD with seven walls at the carriage and three along the span. This is the lightest of the two fit kits. The loss of stiffness is most evident under twist.',[113,117],[124,130]],
T:['Triangle ribs',169.07,'0%','Trial only. Diagonal ribs over a single tunnel help the side walls but do little to stiffen the mounting block. Four walls throughout.',[153,155],[137,142]],
H:['Hex ribs',169.36,'0%','Trial only. A row of shallow hexagons moves the outer wall outward. The rail connection remains the main source of bending. Four walls throughout.',[153,144],[137,135]],
y:['40% reference',213.12,'40%','The previous compact prototype uses four perimeters and gyroid infill around a central tunnel. All options share the same 70 mm guide rods and 80 mm magnet.',[100,100],[100,100]]
}
""" + p[p.index('const bytes='):]
p=p.replace("let mode='y',arm=0,cut=false,hardware=true","let mode='V',arm=0,cut=false,hardware=true,web=false")
p=p.replace("mode==='y'||mode==='x'","true").replace("cut?127:","cut?133:").replace("cut?92:102","cut?78:100")
p=p.replace("show((cut?'cross':mode)+k","show((cut?(web?'web':'cross'):(mode==='L'?'V':mode))+k").replace("if(hardware){","if(hardware&&!web){")
p=p.replace("const [label,grams,rods,note]=OPTIONS[mode]","""const [label,grams,rods,note,flex,twist]=OPTIONS[mode]
 id('flex').textContent=flex[k===2?1:0]+'%'
 id('twist').textContent=twist[k===2?1:0]+'%'""")
p=p[:p.index(" id('note').textContent")]+""" id('note').textContent=web?'A 1.8 mm cross-rib links the sides at the inner end of ball travel. The arch in the rib keeps the lower channel open.':cut?'Two triangular cells sit under the rod seats. The larger hexagonal passage has a pitched roof and a nominal 1.7 mm floor. The end cap and forward half are hidden.':note
"""+p[p.index(" id('grams').textContent"):]
p=p.replace("rods+' mm'","rods").replace("mode==='o'","mode==='y'").replace('grams/241.57','grams/213.12').replace("cut?'Section':label","web?'Cross-rib':cut?'Section':label")
p=p.replace("id('cut').disabled=mode!=='y'","id('web').disabled=id('cut').disabled=mode!=='V'&&mode!=='L'; id('web').setAttribute('aria-pressed',web);id('metal').disabled=web")
p=p.replace("setAttribute('aria-pressed',cut)","setAttribute('aria-pressed',cut&&!web)").replace("setAttribute('aria-pressed',hardware)","setAttribute('aria-pressed',hardware&&!web)")
p=p.replace("e.dataset.mode;cut=false;load()","e.dataset.mode;web=cut=false;load()").replace("id('cut').onclick=()=>{cut=!cut;hardware=true;load()}","""id('cut').onclick=()=>{cut=!cut||web;web=false;hardware=true;load()}
id('web').onclick=()=>{web=!web;cut=web;load()}""")
Path('viewer.js').write_text(p)
p=Path('../bundle.py').read_text().replace("['y','x','c','a','o','cross']","['y','T','H','V','cross','web']").replace("  if i<=7:pack(f'old{k}_{i}')","").replace("Path('iso0.png')","Path('kit/Front.png')").replace("name+'.stl'","name+'.stl'")
Path('bundle.py').write_text(p)
p=Path('../test.cjs').read_text().replace("['o','x','c','a','y']","['y','L','T','H','V']").replace("for(let arm=", "await p.click('#web');await p.click('#web');for(let arm=")
Path('test.cjs').write_text(p)
