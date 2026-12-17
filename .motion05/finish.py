from pathlib import Path as P
import subprocess
v=P('main.js').read_text().replace('tip:[[.05,-1,.03],10,18','tip:[[0,-1,0],5,7').replace("if(m==='head'&&arr[k+2]<132)","if(m==='head'&&arr[k+2]<160)")
v=v.replace("let msg=[gap", """for(let i=0;i<3;i++){$('motor'+i).value=s.dz[i];$('rail'+i).textContent=s.slides[i].toFixed(2)+' mm'}
 let msg=[gap""")
v=v.replace("function sample(gap)", """for(let i=0;i<3;i++)$('motor'+i).oninput=()=>{
 stop();progress=0
 let [p,q,r]=[0,1,2].map(j=>+$('motor'+j).value)
 let x=(q-p)/240,y=(r-(p+q)*.5)/185,deg=180/Math.PI,a=deg*Math.atan(Math.hypot(x,y)),b=a?(360+deg*Math.atan2(-y,-x))%360:0
 if(a>20.0001){update();$('state').textContent='Drive request exceeds 20°';$('state').classList.add('warn');return}
 $('tilt').value=a;$('az').value=b;$('lift').value=(p+q)*.5+120/Math.sqrt(3)*y;update()
}
function sample(gap)""")
P('interactive.js').write_text(v)
subprocess.run(['node_modules/.bin/esbuild','interactive.js','--bundle','--minify','--outfile=app2.js'],check=True)
s=P('out/05 Printer motion.html').read_text().split('<script>')[0]
s=s.replace('max=20 value=20 step=.1','max=20 value=20 step=.00001').replace('max=360 value=0 step=.1','max=360 value=0 step=.00001')
if '<details>' not in s:
 s=s.replace('<div class=box><div id=state>','''<details><summary>Independent Z drives · radial slide travel</summary>'''+''.join(f'<label for=motor{i}>{n} <output id=rail{i}></output></label><input id=motor{i} type=range min=-110 max=90 step=.001>'for i,n in enumerate(['Front left','Front right','Rear']))+'''<p>Move a Z carriage while holding the other two heights. Requests past 20° are rejected. Readouts beside these sliders show rail displacement.</p></details><div class=box><div id=state>''').replace('</style>','details{font-size:13px;margin-top:14px}summary{cursor:pointer;color:#006d68;font-weight:650}button{padding:9px 12px}</style>')
s=s.replace('class=line><button id=near','class=line><button id=near')
P('out/05 Printer motion.html').write_text(s+'<script>'+P('app2.js').read_text()+'</script></html>')
