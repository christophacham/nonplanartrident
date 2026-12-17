import json,shutil,zipfile,html,csv
from pathlib import Path
dst=Path('../../../outputs/R2 250/Sensor mockup')
q=json.load(open('price.json'));r=q['values'];u=q['extra']
def link(url,n):return f'<a href="{html.escape(url)}" target="_blank" rel="noopener">{html.escape(n)}</a>'
page="""<!doctype html><html lang=en><meta charset=utf-8><meta name=viewport content="width=device-width,initial-scale=1"><title>Y120 · European sensor shortlist</title>
<style>body{margin:0;background:#f3f6f7;color:#16303c;font:15px/1.5 system-ui,sans-serif}main{max-width:1150px;margin:32px auto;padding:0 18px}a{color:#046662;font-weight:650}h1{font-size:34px;line-height:1.15;letter-spacing:-1px;margin:7px 0 12px}h2{margin:20px 0 5px;font-size:21px}small{font-size:12px;color:#566c76}p{max-width:89ch;margin:5px 0 12px}.card{background:#fff;border:1px solid #dce6e8;margin:16px 0;border-radius:12px;padding:16px}table{width:100%;border-collapse:collapse;background:white;font-size:14px}td,th{padding:12px 13px;text-align:left;vertical-align:top;border-bottom:1px solid #dee6e9}th{background:#153040;color:#fff}td:first-child{width:18%}td:nth-child(2){width:19%}td:nth-child(3){width:24%}td a,td b{display:block}.ok{background:#def4eb}.box{overflow:auto}input{accent-color:#02675f;width:min(390px,80%)}@media(max-width:760px){table{min-width:805px}h1{font-size:25px}}@media print{.box{overflow:visible}tr{break-inside:avoid}a{color:#133449}table{font-size:10px}}</style><main>
<small>R2 250 · Y120 &nbsp; / &nbsp; 17 DECEMBER 2026</small>
<h1>PC and Raspberry Pi sensor options</h1>
<p>For the mini PC, use a PureThermal 3 with a radiometric FLIR Lepton 3.5. USB video works on Windows and Linux. Per-pixel temperature measurement requires a radiometric capture program and the correct output mode. For coarse temperature logging with a Raspberry Pi, the D55 connects over I²C. The two options are alternatives.</p>
<div class=card><b>Thermal system cost · NOK</b><p>At 10.8365 NOK per euro the PC option is about 3,113 kr for the carrier and core. The Raspberry Pi option is about 882 kr for the thermal array alone. Both figures exclude freight and VAT.</p>
<label>Assumed total delivery per system, ex VAT &nbsp;<output id=show></output></label><br><input type=range min=0 max=850 step=10 value=200 id=slider><p id=result></p><small>Illustrative Norwegian 25% VAT on items and freight. Separate orders can have different delivery costs. Computers, import handling, mounts and cabling are excluded.</small></div>
<script>let slider=document.querySelector('#slider');function calc(){let v=Number(slider.value),cost=eur=>Math.round((eur*10.8365+v)*1.25);document.querySelector('#show').textContent=v+' kr';document.querySelector('#result').textContent='PC kit ≈ '+cost(139.99+147.25)+' kr   /   Pi thermal array ≈ '+cost(81.43)+' kr'}slider.oninput=calc;calc()</script>
<p>Prices below use the quoted tax basis. For EUR or GBP, the kr conversion preserves that same basis. Norwegian delivery and stock require a checkout check. Some European listings ship imported products. The supplier location does not establish country of manufacture.</p>
<div class=box><table><thead><tr><th>Function</th><th>AliExpress reference<br>Before tax and freight</th><th>Supplier or reference<br>Price per unit</th><th>Comparison and limits</th></tr></thead><tbody>"""
for j,(task,part,cost,al,url,shop,val,detail)in enumerate(r):
 alt=link(al,part)+f'{cost:g} kr' if al else part+'<br><small>No comparable quote</small>'
 price=val
 if val[0] in '€£':
  vf=float(val.split()[0][1:]);nok=vf*10.8365/(.83885 if val[0]=='£' else 1);price+=f'<br><b>≈ {nok:.0f} kr</b>'
 page+=f'<tr class="{"ok" if j in [1,2,11] else ""}"><td><b>{task}</b></td><td>{alt}</td><td>{link(url,shop)}{price}</td><td>{detail}</td></tr>'
page+='</tbody></table></div><h2>Checks and references</h2><p>Prices for the XIAO exclude the cable and mounting supplies. A distributor listing for €17.90 was unavailable, so RS Norway is the first choice. The USB thermal board and Lepton core share the amber thermal mount in the hardware study. The D405 uses the PC RealSense SDK. A listing alone does not verify temperature calibration, shipping to Norway or compatibility with every firmware revision.</p>'
page+='<p>'+' · '.join(link(u[i],n) for i,n in enumerate(['ECB, 16 Dec','Norwegian VAT','RS delivery','Seeed specifications','Tilt measurement','Gyro drift','PT3 USB video','Lepton 3.5','Linux radiometry test','Raspberry Pi thermal array','RealSense PC SDK','PT3 mechanical drawing']))+'</p></main></html>'
(dst/'European alternatives.html').write_text(page)
with open(dst/'Supplier prices.csv','w',encoding='utf-8-sig')as f:
 w=csv.writer(f);w.writerow(['Function','Reference','AliExpress NOK excl. taxes and freight','AliExpress link','Supplier link','Seller and part','Price as listed','Comparison notes'])
 for row in r: w.writerow(row[:2]+[row[2]or '']+row[3:])
shutil.copy2('../../../.work-hybrid/node_modules/three/LICENSE',dst/'Three license.txt')
shutil.copy2(dst.parent/'Y-frame 120 degree concept/Voron LICENSE',dst/'Voron license.txt')
(dst/'Read me.md').write_text("""# Y120 sensor installation study

Open **Explore sensors.html** in a current WebGL 2 browser. Everything needed to render the model is inside the file. Try **Underside** and **IMU shelf**, then vary tilt and downhill direction. Use **Level bed** to return both to zero. **European alternatives.html** contains product links and a delivery calculator.

![The IMU mount](Sensor%20shelf.jpg)

## Camera connections

The **Thermal USB** view shows the proposed [PureThermal 3](https://groupgets.com/products/purethermal-3) with a separate [FLIR Lepton 3.5, 500-0771-01](https://oem.flir.com/products/lepton?model=500-0771-01). Connect the board by USB-C data cable to the PC. Start with UVC for a basic image. For temperatures use a radiometric 16-bit capture path, verify the TLinear setting and units and compare against a known reference. The [Linux test project](https://github.com/hsfl/epscor-c3m-flirlepton) documents this specific pair. A colour webcam feed alone loses measurement data.

The [Waveshare MLX90640-D55](https://www.waveshare.com/wiki/MLX90640-D55_Thermal_Camera) is an alternative for Raspberry Pi via I²C. It is a 32 × 24 array for broad trends and needs its own fixture. No app or external cloud is required for these routes. The optical calculator is included as **Camera and sensor planner.html**.

## Recommended first experiment

Use one [Seeed XIAO nRF52840 Sense, 102010469](https://no.rs-online.com/web/p/arduino-compatible-boards-kits/2500968). Its [onboard LSM6DS3TR-C](https://wiki.seeedstudio.com/XIAO_BLE/) provides acceleration and angular rate. It needs firmware to transmit samples to the mini PC. A second board is optional if the supporting table flexes or the printer moves. A rigidly attached S2DW already on the bed can perform the stationary gravity check without buying another board.

1. Use **IMU shelf - side down.stl** at 100% in millimetres. Print a test in dimensionally stable material suited to the actual temperature. The two clearance holes are 20 mm apart along the slot. Check the holes, screw length and rail nuts before fitting. The model shows nominal M3 heads. Two M3 × 8 button screws with compatible slot nuts are a starting point for the 4 mm web. Check engagement and bottoming on your hardware.
2. Mount on the right-facing side of the rear Y120 arm at the teal location, not on a slider. At zero tilt the contact centre is approximately X −185, Y 225.08, Z −321 mm in printer coordinates. This places the board parallel to the bed. The shelf is close to the upper accessory bar with about 1 mm nominal separation. Confirm room for the driver, wire stay and USB plug.
3. The bare printed shelf needs two separate, rigid insulating edge supports, nominally 20 × 2 × 5 mm each. Match their locations to the real board. Keep underside components clear. The CAD only illustrates the supports. Secure the PCB against rotation, strain-relieve the USB cable to the moving carrier and leave a controlled loop clear of motion. Check the board temperature under a hot bed against the actual assembly’s limits. The board cannot measure local sheet bow.
4. If needed, duplicate the mount on the front-facing slot of the fixed front-left post. Its shelf is rotated 90° about Z relative to the moving one. Determine actual board axes with known poses before combining readings. A stationary reference does not remove bed acceleration or establish absolute yaw.
5. Record time, raw X/Y/Z acceleration and angular velocity, board temperature if available, and corresponding commanded machine pose. Use the PC as a logger only during commissioning. Collect gyro zero bias with the platform still. Calibrate accelerometer offset and scale in known orientations, then record a mechanically verified level reference and known positive and negative tilts about both axes. Recheck after heat soak.
6. At rest, average a settled window. For calibrated accelerations a and a0 at the current and reference poses respectively, total change of gravity direction is atan2(norm(cross(a0,a)),dot(a0,a)). Convert radians to degrees. This simple angle assumes a level reference and small yaw. For signed roll and pitch use the calibrated board-to-machine axis mapping, for example roll = atan2(ay,az) and pitch = atan2(−ax,sqrt(ay²+az²)) with +Z up at rest. Check signs against two measured poses.
7. During acceleration, propagate orientation from gyro rates. Correct drift gradually using gravity only in quiet intervals. Reject vibration and linear acceleration. Compare commanded and measured orientations. Use calibrated cameras and fixed fiducials to observe yaw and lateral displacement, plus encoder readheads on Z carriages to validate actual lift via the Y120 kinematics. A simple plane fitted to carriage heights misses the sliding geometry. Check the real nozzle-to-plate gap by probing known points.
8. Across 250 mm, 0.1° tilt error corresponds to roughly 0.436 mm height difference near level. A 0.05 mm height budget across that span allows about 0.0115° before other errors. Treat the IMU as a diagnostic until measured repeatability demonstrates otherwise.

## Geometry and limits

The model uses the project’s Y120 motion equations and level geometry. It displays the plate centre relative to the nominal level position at zero lift, the normal and the three carriage displacements. Its static printer context combines existing Trident, camera and motion studies. The fully assembled context is illustrative and includes simplified geometry. The fixed head, cables, print volume, lighting and clearances do not represent every live Onshape configuration. A slider position is not permission to run a move.

**Proposed instrumentation - level.step** contains the proposed hardware only, placed in printer coordinates at zero bed tilt. The live printer may have a tilted configuration. The file contains the two IMU locations, thermal bridge, stereo camera and approximate positions for scales, vibration, environment and filament sensors. It is a layout study. The sensor zones need mounts, wiring and vendor dimensions. The thermal model uses the PureThermal 3 mounting pattern. The 25.76 × 28.93 mm PCB outline, four 2.2 mm holes on a 20.6756 × 23.8506 mm pattern and sensor socket location follow the [manufacturer CAD](https://groupgets-files.s3.amazonaws.com/PT3/PT3.step). The Lepton lens, USB connector, header keep-outs, stand-offs and supporting plate are simplified. Check the cable exit and screw engagement. The stereo pod is a placeholder for a PC-compatible synchronized USB module. The dial gauge is a temporary reference tool. Alternative cameras, load cells and the laser are excluded from the installed layout.

The STEP reimported with 87 valid solids. No positive-volume intersections above 0.00001 mm³ were detected within the layout or against the project's 249 Y120 solids at the level pose. This check excludes the rest of the frame and movement. The STL is a single solid. Neither print fit nor full-motion, heat or cable clearance has been validated. No edits were made to Onshape Main.

[Analog Devices on gravity sensing](https://www.analog.com/en/resources/app-notes/2020/07/22/16/49/an-1057.html) · [Gyro drift](https://www.analog.com/en/resources/analog-dialogue/raqs/raq-issue-139.html) · [Thermal camera Linux support](https://github.com/hsfl/epscor-c3m-flirlepton)
""")
from zipfile import ZipFile,ZIP_DEFLATED
file=dst.parent/'Y120 - sensor study.zip'
with ZipFile(file,'w',ZIP_DEFLATED,compresslevel=5)as z:
 for f in sorted(dst.glob('*')):z.write(f,'Sensor mockup/'+f.name)
with ZipFile(file)as z:assert z.testzip() is None
print(file.resolve(),file.stat().st_size)
