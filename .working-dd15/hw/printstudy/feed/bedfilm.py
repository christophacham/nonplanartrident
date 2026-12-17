s=open('film.cjs').read()
s=s.replace("const browser=await", "const model=process.argv[2]||'tube';const count=model==='bloom'?731:641;const browser=await").replace('width:2700,height:1040','width:1400,height:1020').replace("deviceScaleFactor:1.50","deviceScaleFactor:1.75")
s=s[:s.index(" await p.route('**/render-pair'")]+""" await p.route('**/render-pair',r=>r.fulfill({contentType:'text/html',body:'<style>body{margin:0}iframe{width:1390px;height:938px;border:none}</style><iframe src="/hardware/?head=01&view=print&feed=1&model='+model+'"></iframe>'}));
"""+s[s.index(" await p.addInitScript"):]
s=s.replace("fs.mkdirSync('movie'","fs.mkdirSync('frames-'+model").replace(' await p.evaluate(async()=>{',' await p.evaluate(async({count,model})=>{',1).replace('output.width=1920;output.height=1080','output.width=1480;output.height=1370').replace('0,0,1920,1080','0,0,1480,1370')
s=s.replace("text('Twist bloom',532,76,28,muted);text('Filament feed',1000,76,32,frost,700);","text('DownDraft   /   2 × 4010',517,76,27,muted);text(model==='bloom'?'Twist bloom':'Wave tube',1430,76,31,frost,700,'right');")
s=s.replace('[[50,124,882,750],[964,124,906,750]]','[[50,116,1380,1100]]').replace('for(let i=0;i<2;i++){','for(let i=0;i<1;i++){').replace("docs[1].querySelectorAll","docs[0].querySelectorAll").replace('927,21','1261,19').replace('973,32','1306,31')
s=s[:s.index("    stat('TURN'")]+"""    stat('TURN',Math.min(Math.floor(t)+1,count)+' / '+count,50);stat('BED TILT',tilt,342,mint);
    stat('EXTRUDED',pos[0],590,orange);stat('SPOOL TURNS',pos[1],870,mint);stat('PLA REMAINING',pos[2],1160);
    fill('#29373d',50,1338,1380,6,3);if(t>0)fill(mint,50,1338,1380*t/count,6,3)
"""+s[s.index("    return output.toDataURL"):]
s=s.replace('value<730','value<count-1.1').replace(' });\n const snap',' },{count,model});\n const snap').replace("fs.writeFileSync('movie/'","fs.writeFileSync('frames-'+model+'/'").replace("process.argv[2]==='test'","process.argv[3]==='test'").replace('await snap(0,381.18);await snap(1,731);','await snap(0,model==="bloom"?381.18:327.66);await snap(1,count);').replace("i<=701","i<=Math.floor((count-.05)*24/25)")
s=s.replace("for(let j=0;j<45;j++){fs.copyFileSync('movie/0743.jpg','movie/'+String(i++).padStart(4,'0')+'.jpg')}","const last='frames-'+model+'/'+String(i-1).padStart(4,'0')+'.jpg';for(let j=0;j<36;j++){fs.copyFileSync(last,'frames-'+model+'/'+String(i++).padStart(4,'0')+'.jpg')}")
open('bedfilm.cjs','w').write(s)
