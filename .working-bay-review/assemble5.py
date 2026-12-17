from pathlib import Path
import json,subprocess
s=Path('review.js').read_text().replace("k==='LN'?'#85ddff':c","c")
meta={
'layout':['All five WAGOs','Routing concept · underside','The display marks the front. Two new connectors sit between the Pi leads and the right motor. Hide the skirts and inlet to see all three original connectors at the rear.',[['Rear left','3 existing WAGO 221-415s'],['Front right','2 proposed 221-415s for DC distribution'],['Changes in this view','The J1 and J5 placeholders and the assumed frame lead are omitted.'],['Open checks','Terminal assignments, protective earth, cable retention and service access.']]],
'rear':['Original rear corner','Access study','The blower leads follow the outer edge of the side connector. The two rear connectors sit behind the inlet and switch. Toggle the covers to see how much they hide.',[['2780','Left rail'],['2782 and 2783','Rear rail'],['2784','Existing carrier on two frame screws'],['Open check','Actual lever travel with the inlet fitted.']]],
'iso':['Original carrier','Existing hardware','The two ears fasten the carrier to the rear and left rails. All three connectors use the same five-position body.',[['Parts','3 connectors, 1 carrier and 2 mounting screws'],['Mount','Existing frame slots']]],
'dc':['Front DC pair','Proposed routing','The tray sits just behind the display on panel 03. Its two cable ties pass through existing webs. Wire entries face the Octopus.',[['Left connector','Proposed 24 V distribution'],['Right connector','Proposed 0 V distribution'],['Existing tie points','HX008 and HX002'],['Open check','Retention, bend space and access to the two ties.']]],
'dciso':['DC tray','Proposed hardware','The raised tray leaves room for the fan leads beneath the two connector entries. The gold loops represent the two ties.',[['Carrier','70.6 × 34.6 × 22.45 mm'],['Tie spacing','35.2 mm'],['Deck changes','No new holes proposed']]],
'deck':['Mounting surfaces','Underside','The front pair sits on the smaller of the two forward panels. The original bracket spans the rear corner.',[['01','Octopus, relay and controller'],['02','Power supplies'],['03','Proposed DC tray'],['04','Rear cable runs beside the original holder']]]}
tags={'layout':[[-266,64,-543,'5 V'],[-275,193,-556,'24 V PSU'],[-120,190,-544,'Octopus'],[-102,319,-540,'SSR'],[-326,367,-516,'3 existing',-2],[-121,25,-530,'2 proposed',-2]],'rear':[[-366,325,-516,'2780',1],[-338,368.7,-516,'2782',2],[-306,368.7,-516,'2783',2]],'dc':[[-137,28,-530,'24 V',-2],[-104,28,-530,'0 V',-2],[-146.98,47,-514,'HX008',2],[-111.78,47,-514,'HX002',2]]}
tags['dciso']=tags['dc'];tags['iso']=tags['rear'];tags['deck']=[[-265,155,-517,'02 · Power'],[-120,195,-518,'01 · Controller'],[-118,58,-511,'03 · Front'],[-267,346,-513,'04 · Rear']]
s=s[:s.index('const info=')]+'const info='+json.dumps(meta)+';\n'+s[s.index('const preset='):]
s=s[:s.index('const tagMap=')]+'const tagMap='+json.dumps(tags)+';\n'+s[s.index('let active='):]
s=s.replace('[-195,158,-530],[0,0,-1],438,503','[-195,190,-526],[0,0,-1],435,436').replace('[-325,337,-510],[.17,-.26,-1],154,128','[-311,335,-511],[.13,-.21,-1],176,132')
s=s.replace("||(!$('extra').checked&&active==='mismatch'&&l.dataset.mock)",'')
s=s[:s.index(" if(g==='dc')")]+""" if(g==='wire'||g==='ties'||g==='shell')vis=$('wires').checked;
 if($('extra').checked){if(g==='wire')vis=vis&&/^(A|D1|K0[45]|EV|V0|LP|LN)/.test(n);if(g==='ties'||g==='shell')vis=false}
 if(active==='deck')vis=['deck','corner','dc','frame','rails','skirt','motors'].includes(g);
"""+s[s.index(" if(active==='iso')"):]
s=s.replace("if(!$('cover').checked&&['iec','skirt','display'].includes(g))","if(!$('cover').checked&&['iec','skirt','display'].includes(g))")
s=s.replace(" for(let m of parts)", " $('extra').disabled=!$('wires').checked;for(let m of parts)")
s=s[:s.index(" $('cover').checked=")]+""" $('cover').checked=['deck','layout'].includes(k);$('wires').checked=['layout','rear','dc'].includes(k);$('extra').checked=false;
 $('cover').disabled=['deck','iso','dciso','dc'].includes(k);$('wires').disabled=['deck','iso','dciso'].includes(k);
"""+s[s.index(" resize();update()"):]
s=s.replace("cam.zoom=1;","cam.zoom=1;").replace("function update(){","function update(){\n if(active==='layout'){let vis=$('cover').checked;H=vis?508:436;let centerY=vis?158:190,shift=centerY-cam.userData.centerY;ctrl.target.y+=shift;cam.position.y+=shift;cam.userData.centerY=centerY;ctrl.update();resize()}")
s=s.replace(" if(ctrl)ctrl.dispose();"," cam.userData.centerY=mid[1];if(ctrl)ctrl.dispose();")
s=s.replace("$('fit').onclick=()=>{ctrl.reset();resize()};","$('fit').onclick=()=>{ctrl.reset();cam.userData.centerY=preset[active][0][1];update();resize()};")
Path('five.js').write_text(s)
t=Path('page.tpl').read_text().replace('Where the WAGOs sit','Five WAGOs · Wiring study').replace('Mounting and clearance review','Five WAGOs · Placement study').replace('Current wires','Wiring').replace('J mockups','Distribution leads only').replace('Skirts & inlet','Skirts, display & inlet')
t=t[:t.index('<button data-v=')]+''.join('<button data-v="'+k+'">'+name+'</button>'for k,name in [('layout','Full bay'),('rear','Rear corner'),('dc','Front pair'),('iso','Rear carrier'),('dciso','Front tray'),('deck','Deck')])+t[t.index('</nav>'):]
t=t[:t.index('<div class="legend">')]+"""<div class="legend"><div><i style="background:#ef8a20"></i>WAGO levers</div><div><i style="background:#426978"></i>Proposed DC tray</div><div><i style="background:#996ce8"></i>Unconfirmed controller, 5 V adapter and bond</div></div>"""+t[t.index('<dl id='):]
t=t[:t.index('<footer>')]+"""<footer>Mechanical study only. Leads stop at the limits of the bay view. Colours, terminal positions and protective earth paths are illustrative. Check cable retention and physical access before building. Main and the wiring CSV are unchanged."""+t[t.index('<a href=',t.index('<footer>')):]
Path('page5.tpl').write_text(t)
exec(Path('build.py').read_text().replace('review.js','five.js').replace('roll.js','rolled5.js').replace('page.tpl','page5.tpl').replace('scene.dat','scene5.dat').replace('Inspect mounts.html','Five WAGOs.html'))
Path('qa5.cjs').write_text(Path('check.cjs').read_text().replace('Inspect mounts','Five WAGOs').replace("'mismatch',","").replace("qa-","five-"))
