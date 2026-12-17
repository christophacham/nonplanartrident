from pathlib import Path as P
import subprocess
s=P('shell.html').read_text().replace('Trident R2 • Y120 installed motion','05  /  Trident R2 • Y120 + Dual 4010').replace('340px','350px').replace('Bed motion','Printer motion').replace('TRIDENT R2 250 / Y120','05  /  Y120 + DUAL 4010').replace('<button data-view=top>Top</button>','<button data-view=top>Top</button><button data-view=tip>Nozzle</button>').replace('max=30 value=20','max=20 value=20').replace('value=5 step','value=0 step')
s=s.replace('<hr><b>Z travel','''<label for=x>Head X offset <output id=xv></output></label><input id=x type=range min=-125 max=125 value=0 step=.01>
<label for=y>Bridge Y offset <output id=yv></output></label><input id=y type=range min=-120 max=125 value=0 step=.01>
<hr><b>Z travel''')
s=s.replace('Plate to limit plane','Sheet to beam plane').replace('id=plane></output></label>','id=plane></output></label><label>Tip centre to plane · Z <output id=tipgap></output></label><label>Lowest head point · Z gap <output id=edge></output></label>')
s=s[:s.index('<p>Play moves')]+'''<div class=line><button id=near>0.20 mm test</button><button id=clear>0.40 mm test</button></div>
<p>Play cycles through level lift, XY travel and a 20° orbit. Use the two tests to compare nozzle rim clearance at the same heading.</p>
<p>Coordinates are relative to the installed CAD datum. Live warnings use Z and rail limits, the −172 mm beam plane, the front-left cutter region and the head above an infinite sheet plane. Plane distances outside the square are projections. Mesh collision results are in the CSV files.</p>
<p>Rigid kinematics only. No moving cables, belts, deposited material, compliance or motor dynamics. The study does not send commands to the printer.</p></aside>'''+s[s.index('<script type=application/json'):]
v=P('viewer.js').read_text().replace("'drives','gantry'","'drives','gantry','blowers','deck','stop','fixedkit'").replace('const views={machine:[[.57,-1,.35],764,710','const views={tip:[[.05,-1,.03],10,18,[0,13.169,105.55]],machine:[[.43,-1,.25],830,865').replace('camera.position.copy(orbit.target)','camera.position.copy(orbit.target)').replace("['under','top'].includes(n)","['under','top','tip'].includes(n)")
v=v[:v.index('function update()')]+"""
const probe=[],sheet=[],Z=v(0,0,1),zero=v(0,0,0);
for(let {m,mesh} of list){
 let arr=mesh.geometry.attributes.position.array;
 if(m==='head'||mesh.name.includes('Spring sheet'))for(let k=0;k<arr.length;k+=3){
  if(m==='head'&&arr[k+2]<132)probe.push(arr[k],arr[k+1],arr[k+2]);
  if(mesh.name.includes('Spring sheet'))sheet.push(arr[k],arr[k+1],arr[k+2]);
 }
}
let lastTip=null
function update(){
 let [a,b,l,x,y]=['tilt','az','lift','x','y'].map(id=>+$(id).value)
 let s=pose(a,b,l),ghost=$('ghost').checked;
 s.map.head=new T.Matrix4().makeTranslation(x,y,0);s.map.beam=new T.Matrix4().makeTranslation(0,y,0);
 let tip=v(x-.004,y+13.1689677,105.5512)
 if(active==='tip'){
  let delta=tip.clone().sub(lastTip||v(0,13.169,105.55));orbit.target.add(delta);camera.position.add(delta);lastTip=tip.clone()
 }else lastTip=null
 for(let {mesh,m,k} of list){
    if(fixed.has(m)){
      let trans=ghost&&m!=='drives';mesh.material.opacity=m==='panels'?(ghost?.055:.18):(trans?.095:1);mesh.material.depthWrite=!trans&&m!=='panels';mesh.visible=active!=='tip';continue
    }
    mesh.visible=m!=='bed'||$('plate').checked
    if(active==='tip')mesh.visible=m==='head'||m==='bed'
    mesh.matrix.copy(s.map[m]||s.map[m+k]||s.map.bed);mesh.matrixWorldNeedsUpdate=true
 }
 $('adeg').textContent=fmt(a)+'°';$('bdeg').textContent=fmt(b)+'°';$('mm').textContent=l.toFixed(2)+' mm';$('xv').textContent=fmt(x)+' mm';$('yv').textContent=fmt(y)+' mm'
 let gap=Math.min(...s.slides.map((q,i)=>Math.min(q+(i===2?48:37.5),(i===2?15:25.5)-q)))
 let R=s.map.bed.elements,z=-Infinity;
 for(let j=0;j<sheet.length;j+=3)z=Math.max(z,R[2]*sheet[j]+R[6]*sheet[j+1]+R[10]*sheet[j+2]+R[14])
 let N=Z.clone().transformDirection(s.map.bed),P=v(0,0,32.600037).applyMatrix4(s.map.bed)
 let d=tip.clone().sub(P).dot(N)/N.z,local=tip.clone().addScaledVector(Z,-d).applyMatrix4(s.map.bed.clone().invert())
 let out=Math.abs(local.x)>127||local.y< -111.282||local.y>142.718;
 let edge=Infinity
 for(let j=0;j<probe.length;j+=3) edge=Math.min(edge,(probe[j]+x-P.x)*N.x+(probe[j+1]+y-P.y)*N.y+(probe[j+2]-P.z)*N.z)
 edge/=N.z;
 $('tipgap').textContent=d.toFixed(3)+' mm';$('edge').textContent=edge.toFixed(3)+' mm';
 let plane=139-z,low=-110-Math.min(...s.dz)+l,high=Math.min(90-Math.max(...s.dz)+l,plane+l)
 $('bounds').textContent=Math.ceil(low-.00001)+' to '+Math.floor(high+.00001)+' mm'
 $('gap').textContent=gap.toFixed(2)+' mm';$('plane').textContent=fmt(plane)+' mm'
 s.dz.forEach((d,i)=>{$('z'+i).textContent=fmt(d);$('bar'+i).style.bottom=Math.max(0,Math.min(100,(d+110)/2))+'%'})
 let msg=[gap<0?'Rail limit':'',Math.min(...s.dz)<-110.0001||Math.max(...s.dz)>90.0001?'Z stroke exceeded':'',plane<-.0001?'Sheet above beam plane':'',out?'Tip outside sheet square':'',edge<0?'Head crosses sheet plane':'',x<=-117&&y< -98?'Cutter stop region':''].filter(Boolean)
 $('state').textContent=msg.join(' · ')||'Within displayed limits';$('state').classList.toggle('warn',msg.length>0);draw()
}
function sample(gap){
 stop();progress=0;for(let [i,n] of Object.entries({tilt:20,az:0,lift:37.26765-gap,x:-84,y:0}))$(i).value=n
 lastTip=null;show('tip')
}
$('near').onclick=()=>sample(.2);$('clear').onclick=()=>sample(.4)
"""+v[v.index('function stop()'):]
v=v.replace("let a=0,b=0,l=0","let a=0,b=0,l=0,x=0,y=0").replace(" $('tilt').value=a;", """ let theta=b*Math.PI/180,rad=90*Math.min(sm(Math.min(1,Math.max(0,(p-8)/3))),sm(Math.min(1,(24-p)/3)))
 if(p>=8){x=rad*Math.cos(theta);y=rad*Math.sin(theta)}
 else {x=100*Math.sin(p*Math.PI/4);y=86*Math.sin(p*Math.PI/2)}
 $('x').value=x;$('y').value=y;
 $('tilt').value=a;""").replace("['tilt','az','lift']","['tilt','az','lift','x','y']").replace('playing=true;startTime','if(active==="tip")show("front");playing=true;startTime')
v=v.replace("size();update()","if(n==='tip')lastTip=null;size();update()")
P('main.js').write_text(v)
subprocess.run(['node_modules/.bin/esbuild','main.js','--bundle','--minify','--outfile=app.js'],check=True)
s=s.replace('min=-110 max=90 value=0 step=.1','min=-110 max=90 value=0 step=.0001').replace('Centre lift range','Z + beam range').replace('0.20 mm test','0.20 mm test').replace('__DATA__',P('data.b64').read_text()).replace('__JS__',P('app.js').read_text())
P('out/05 Printer motion.html').write_text(s)
