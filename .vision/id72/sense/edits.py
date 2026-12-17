from pathlib import Path
import json
q=json.load(open('price.json'));r=q['values'];u=q['extra']
p=Path('package.py');s=p.read_text()
s=s[:s.index('<h1>Where')]+'''<h1>PC and Raspberry Pi sensor options</h1>
<p>For the mini PC, use a PureThermal 3 with a radiometric FLIR Lepton 3.5. USB video works on Windows and Linux. Per-pixel temperature measurement requires a radiometric capture program and the correct output mode. For coarse temperature logging with a Raspberry Pi, the D55 connects over I²C. The two options are alternatives.</p>
<div class=card><b>Thermal system cost · NOK</b><p>At 10.8365 NOK per euro the PC option is about 3,113 kr for the carrier and core. The Raspberry Pi option is about 882 kr for the thermal array alone. Both figures exclude freight and VAT.</p>
<label>Assumed total delivery per system, ex VAT &nbsp;<output id=show></output></label><br><input type=range min=0 max=850 step=10 value=200 id=slider><p id=result></p><small>Illustrative Norwegian 25% VAT on items and freight. Separate orders can have different delivery costs. Computers, import handling, mounts and cabling are excluded.</small></div>
<script>let slider=document.querySelector('#slider');function calc(){let v=Number(slider.value),cost=eur=>Math.round((eur*10.8365+v)*1.25);document.querySelector('#show').textContent=v+' kr';document.querySelector('#result').textContent='PC kit ≈ '+cost(139.99+147.25)+' kr   /   Pi thermal array ≈ '+cost(81.43)+' kr'}slider.oninput=calc;calc()</script>
''' + s[s.index('<p>Prices below'):]
s=s.replace('European listing<br>','Supplier or reference<br>').replace("'European link'","'Supplier link'").replace('[1,2,8,11,12]','[1,2,11]')
s=s[:s.index('The thermal P2')]+'''The USB thermal board and Lepton core share the teal and amber hardware study. The D405 uses the PC RealSense SDK. A listing alone does not verify temperature calibration, shipping to Norway or compatibility with every firmware revision.</p>'
page+='<p>'+' · '.join(link(u[i],n) for i,n in enumerate(['ECB, 16 Dec','Norwegian VAT','RS delivery','Seeed specifications','Tilt measurement','Gyro drift','PT3 USB video','Lepton 3.5','Linux radiometry test','Raspberry Pi thermal array','RealSense PC SDK','PT3 mechanical drawing']))+'</p></main></html>'
''' + s[s.index("(dst/'European alternatives.html')"):]
s=s.replace("teal and amber hardware study","amber thermal mount in the hardware study")
s=s.replace('The thermal housing assumes a TC001. Refit the cradle for a Thermal Master P2.', 'The thermal model uses the PureThermal 3 mounting pattern. The 25.76 × 28.93 mm PCB outline, four 2.2 mm holes on a 20.6756 × 23.8506 mm pattern and sensor socket location follow the [manufacturer CAD](https://groupgets-files.s3.amazonaws.com/PT3/PT3.step). The Lepton lens, USB connector, header keep-outs, stand-offs and supporting plate are simplified. Check the cable exit and screw engagement. The stereo pod is a placeholder for a PC-compatible synchronized USB module.').replace('75 valid solids','87 valid solids').replace('https://github.com/jcalvinowens/ircam-viewer','https://github.com/hsfl/epscor-c3m-flirlepton')
s=s.replace('## Recommended first experiment','''## Camera connections

The **Thermal USB** view shows the proposed [PureThermal 3](https://groupgets.com/products/purethermal-3) with a separate [FLIR Lepton 3.5, 500-0771-01](https://oem.flir.com/products/lepton?model=500-0771-01). Connect the board by USB-C data cable to the PC. Start with UVC for a basic image. For temperatures use a radiometric 16-bit capture path, verify the TLinear setting and units and compare against a known reference. The [Linux test project](https://github.com/hsfl/epscor-c3m-flirlepton) documents this specific pair. A colour webcam feed alone loses measurement data.

The [Waveshare MLX90640-D55](https://www.waveshare.com/wiki/MLX90640-D55_Thermal_Camera) is an alternative for Raspberry Pi via I²C. It is a 32 × 24 array for broad trends and needs its own fixture. No app or external cloud is required for these routes. The optical calculator is included as **Camera and sensor planner.html**.

## Recommended first experiment''')
p.write_text(s)
dst=Path('../../../outputs/R2 250/Sensor mockup');p=dst.parent/'Camera and sensor planner.html';s=p.read_text()
s=s.replace('AliExpress shortlist','PC and Pi shortlist').replace('Add thermal','PC thermal').replace('Thermal + 3 Z scales','PC thermal + 3 Z scales').replace('<button data-p=3>','<button data-p=4>Pi thermal</button><button data-p=3>').replace('Listings checked 17 December 2026 for Norway. Prices exclude tax, delivery, brackets, cables and any interface boards.', 'Price estimates on 17 December 2026. The PC thermal kit price includes both the sensor and carrier. The Pi option includes only the sensor. Excludes tax, delivery, host computers, brackets and cables.').replace('Will the TC001 cover the plate?','Thermal plate coverage').replace('<svg viewBox=', '<select id="optics" aria-label="Thermal field of view"><option value="pc">PC · Lepton 3.5</option><option value="pi">Pi · MLX90640-D55</option></select><svg viewBox=')
s=s[:s.index('Assumes a <a')]+'''<a href="https://oem.flir.com/products/lepton?model=500-0771-01">Lepton 3.5</a> uses 57° horizontal and a 160 × 120 square-pixel estimate for height. The <a href="https://www.waveshare.com/wiki/MLX90640-D55_Thermal_Camera">Pi array</a> uses 55° × 35° and 32 × 24 samples. '''+s[s.index('A raised part'):]
s=s.replace("'<label><div><a target=\"_blank\" rel=\"noopener\" href=\"https://www.aliexpress.com/item/'+id+'.html\">'","'<label><div><a target=\"_blank\" rel=\"noopener\" href=\"'+(id.startsWith('http')?id:'https://www.aliexpress.com/item/'+id+'.html')+'\">'")
lines=s.splitlines()
for j,line in enumerate(lines):
 if 'TOPDON TC001' in line:lines[j]=json.dumps(['PureThermal 3 + Lepton 3.5','PC · USB carrier + separate 500-0771-01 core',3112.68,r[1][4]])+','
 if "['OV9281 stereo USB'" in line:lines[j]=json.dumps(['XIAO Sense','Bed IMU · USB controller',178.32,r[0][4]])+','
 if "['MLX90640'," in line:lines[j]=json.dumps(['Waveshare MLX90640-D55','Raspberry Pi · I²C temperature array',882.42,r[11][4]])+','
s='\n'.join(lines).replace('<section id=items></section>', '<section id=items></section><p>PC kit requires the <a href="'+r[2][4]+'">Lepton 3.5 core</a> as well as the linked USB carrier. The single kit price counts both.</p>')
s=s.replace('3],[]][p];','3],[],[1,2,1,0,0,0,0,0,1]][p];get("optics").value=p===4?"pi":"pc";draw();')
s=s.replace('w=2*d*Math.tan(28*Math.PI/180),h=2*d*Math.tan(21*Math.PI/180)','pi=get("optics").value==="pi",w=2*d*Math.tan((pi?27.5:28.5)*Math.PI/180),h=pi?2*d*Math.tan(17.5*Math.PI/180):w*.75').replace('w/256','w/(pi?32:160)').replace("get('dist').oninput=draw;draw()","get('optics').onchange=draw;get('dist').oninput=draw;draw()")
assert 'id.startsWith' in s
p.write_text(s);(dst/p.name).write_text(s)
