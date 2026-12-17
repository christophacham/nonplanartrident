import json,base64,pickle,numpy as np
from pathlib import Path
s=Path('../sense')
parts=[q for q in json.load(open(s/'addons.json')) if q[0] in ('bridge',)]+json.load(open('newscales.json'))
for i,n,c,b,t in pickle.load(open('../../../.working-dd15/hw/10.pkl','rb')):
 if i not in [372,381,390,477,480,489,494]:continue
 parts.append(['post','405269'if i in[477,480,489] else '8c98a7',base64.b64encode(t.vertices.astype('f4').tobytes()).decode(),base64.b64encode(t.faces.astype('u4').tobytes()).decode()])
Path('new.json').write_text(json.dumps(parts))
js=(s/'scene.js').read_text()
js=js.replace("const views={","""const views={
lf:[[-1,.65,.3],[-397,14,-349],125,145,'Left readhead','A rigid tab from the vertical fork reaches around the post. The backing is 14 mm wide to bridge the slot. Readhead size and 1 mm tape gap are assumptions.'],
rf:[[1,.6,.34],[10,14,-349],125,145,'Right readhead','Test this side first. Use a stiff adjustable tab on the fork and check alignment over full travel before trusting counts.'],
rear:[[1,-.58,.4],[-186,382,-349],151,160,'Rear readhead','The track now faces right on the rear centre upright, inside the rear panel. It stops below the upper brace. The teal volume is reserved for a fork bracket.'],""")
js=js.replace("The four existing cameras are grey. Teal shows motion sensors, amber marks the thermal camera and scale locations, violet marks stereo and green marks ambient or filament sensors.","The USB thermal bridge and three scale positions are proposals. This context view omits moving cables. Open the sightline study to see occlusion.")
js=js.replace("The scale tracks are fixed and the three readers follow the individual carriages. Amber boxes mark proposed measurement zones. They need purpose-built standoffs and a cable sweep check.","Fixed amber scales face the orange readers. Teal tabs follow each vertical carriage. Toggle tilt to compare the three displacements. The tabs and gap are fit allowances.").replace("The front stereo pod is a separate USB option.","The lens is 205 mm above the frame.")
js=js.replace("obj.visible=mode==='all'", "obj.visible=(mode==='all'&&m!=='post')||(['lf','rf','rear'].includes(mode)&&(isBed||m==='tape'||m==='post'))").replace("isBed||m==='tape'))","isBed||m==='tape'||m==='post'))")
js=js.replace("['ref','z','lens','thermal']","['lf','rf','rear','z','lens','thermal']")
js=js.replace("for(let [n,p,x]of [['imu'", "for(let [n,p,x]of [['imu'")
j=js.index(' for(let [n,p,x]of');k=js.index('for(let a of document',j)
js=js[:j]+""" for(let [n,p,x]of [['bridge',[-195,156,191],'right'],['read0',[-214,-140.082,-38],'left'],['read1',[214,-140.082,-38],'right'],['read2',[19,249.918,-38],'right']])addTag(n,p,x)
 """+js[k:]
js=js.replace("['imu','bridge','stereo','ref','feed']","['bridge']").replace("ctl.target.copy(z)","if(['lf','rf','rear'].includes(mode))z.z+=pose(+$('tilt').value,+$('heading').value,0).dz[['lf','rf','rear'].indexOf(mode)];ctl.target.copy(z)")
js=js.replace("span=h;wide=w;", "span=h;wide=w;").replace("function update(){","function update(){").replace("for(let [name,obj]of Object.entries(groups)){","""if(['lf','rf','rear'].includes(mode)){let j=['lf','rf','rear'].indexOf(mode);let dz=views[mode][1][2]+S.dz[j]-ctl.target.z;cam.position.z+=dz;ctl.target.z+=dz;cam.updateMatrixWorld()}
 for(let [name,obj]of Object.entries(groups)){""")
js=js.replace("show('all');$('status')","show('z');$('status')")
Path('model.js').write_text(js)
page=(s/'shell').read_text()
page=page[:page.index('<nav>')]+"""<nav><button data-v=z>Z scales</button><button data-v=lf>Left</button><button data-v=rf>Right</button><button data-v=rear>Rear</button><button data-v=all>Printer</button><button data-v=lens>Bridge</button><button data-v=thermal>Lens</button>"""+page[page.index('</nav>'):]
page=page.replace('The shelf view follows the bed.','Brackets lack fasteners and adjustment slots.').replace('Bed orientation','Z feedback').replace('Optional hardware','Show sensors').replace('R2 250 · CONCEPT','R2 250 · FIT STUDY')
Path('model.tpl').write_text(page)
