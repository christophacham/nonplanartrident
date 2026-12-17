from zem import *
import shutil,zipfile,subprocess,yaml
base=out.parent/'70 CEF'
for sub in ['Klipper','Streaming']:
 shutil.copytree(base/sub,out/sub,dirs_exist_ok=True)
s=out/'Streaming'
(s/'ports.example.txt').write_text('# Example only. Replace each path and confirm MJPG sizes and rates on the actual webcam.\nC /dev/video0 1920x1080 30\nE /dev/video2 1920x1080 30\nF /dev/video4 1920x1080 30\n')
cfg=subprocess.check_output(['python','commission.py','config','ports.example.txt'],cwd=s)
assert len(yaml.safe_load(cfg)['streams'])==3
(s/'go2rtc.example.yaml').write_bytes(cfg)
shutil.copyfile(base/'LED cuts.csv',out/'LED cuts.csv')
d=out/'Lighting';d.mkdir(exist_ok=True)
for f in (base/'Print').glob('L*stl'):shutil.copyfile(f,d/f.name)
rows=list(csv.reader((base/'AliExpress.csv').open()))
with (out/'AliExpress.csv').open('w')as f:
 w=csv.writer(f);w.writerow(rows[0]);w.writerow(['Camera','https://www.aliexpress.com/item/1005013675585843.html','ZEMNIO 2MP 60FPS / Focus 2.4mm',3,204.38,613.14,'Price observed 16 December 2026. Test one camera and the socket sample first. USB-C with USB-A adapter advertised.'])
 for r in rows[2:]:
  if r[0] not in ['Conditional USB lead','Host option 1','Host option 2']:w.writerow(r)
# standalone parameter source for the reference and three camera cradles
src=out/'Source';src.mkdir(exist_ok=True)
g=Path('zem.py').read_text().split('def check():')[0].replace("Path('../outputs/R2 250/ZEMNIO CEF')","Path(__file__).resolve().parent/'rebuild'")
g=g.replace("def cutgate(b):","def cutgate(b):")
zz=Path('zbuild.py').read_text().split("pickle.dump(rec")[0].replace('from zem import *','')
(src/'mounts.py').write_text(g+'\n'+zz+'''
kit.export(str(out/'Camera stations only.step'))
''')
(src/'requirements.txt').write_text('cadquery==2.8.0\ntrimesh==5.2.5\nnumpy==2.5.5\nscipy==1.18.1\n')
compile((src/'mounts.py').read_text(),'mounts.py','exec')
(out/'Read me.md').write_text('''# ZEMNIO · Trident R2 250 CEF

[Main assembly](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/e1fc7d536dc0dd2fdafa8b66) · [71 ZEMNIO CEF](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/fc9cb2ec2eafab9492599f3a) · [AliExpress camera](https://www.aliexpress.com/item/1005013675585843.html)

Use three identical **2MP 60FPS / Focus 2.4mm** cameras. Set focus individually using the manual ring. The nominal lens focal length controls framing and the ring sets the distance of best focus. The listing advertises Linux UVC, USB-C and an adapter for USB-A. The 15 × 15 mm body and nominal 22 mm short lens assembly follow its product illustrations. The exact lens projection varies. This is a mechanical reference built from the listing. The 8 mm body depth, 14 mm projection, focus ring, glass and cable relief are fit assumptions. The USB lead and strain relief are absent from the model.

![C, E and F brackets](Mounts.jpg)

## Test one housing first

Open **H2S - sample.3mf** or print one fit coupon and one retainer. Trial-fit an actual camera before printing the entire set. The aperture is 16 mm, the square pocket is 15.55 mm and the body seat to keeper is 8.5 mm. Measure the rear body depth separately from the focus ring. A different short barrel length changes the optical position. Check the cable exit and the maximum diameter through the full focus adjustment. Never force the lens through the aperture or compress the cable. If the case differs, adjust the CAD before installation.

Slide the camera in from behind with the lens through the circular opening. Align the lead with a side slot or the open keeper notch. Slide the keeper across the rear grooves before fastening the assembly to the frame. Use a thin nonconductive pad to take up any end play and secure the keeper against lateral movement with a removable, heat-rated retaining tape. Confirm it cannot slide out under vibration. Relieve cable tension on the fixed extrusion. Keep the ring free to turn.

**H2S - mounts.3mf** contains all three brackets and three keepers. Both projects use the Bambu H2S 0.4 mm profile, 0.16 mm layers, four walls and the project's ASA filament slot. Bambu Studio 2.9.2.65 returned successful test slices with empty warning fields. Estimates were 36 min 37 s / 2.13 g for the coupon with keeper, and 1 h 40 min 38 s / 15.82 g for the complete mounts plate including startup. Inspect support removal around the crossrail arm, sockets and cable slots. Verify temperature, material, support and printer settings in your own slicer. These are unprinted prototypes.

## Where to fit them

Facing the printer from the screen side, the rear bracket C bolts into the underside of the fixed rear 240 mm crossrail. The two screw axes are 39 and 59 mm from the right end. E is on the inner face of the front left upright and F on the inner face of the front right upright. Both have screw axes 202 and 215 mm down from the top of the frame (CAD Z −222 and −235 mm). Use two M3 × 8 button screws and suitable M3 nuts for the 6 mm extrusion slots per camera. Check the thread depth with your actual nuts. Existing LED parts are unchanged. The six LED wedges are in Lighting for a new build only.

## Focus and framing

With the machine cold and stationary put a fine printed target near the centre at nozzle height. Start C at about 230 mm and E and F at about 210 mm from the lens. Focus with the final lighting and capture mode at native resolution. Check a nearer and farther target from each side. These numbers are starting distances, not marks you can dial on the ring. At close range one view may blur while the other two are sharper. Optimize for the positions where you actually print. Lock the ring only after checking all three feeds.

The ray screen uses an ideal rectilinear 16:9 lens. The actual 2.4 mm lens field was not confirmed. A 77° horizontal field is a test assumption, roughly what a 3.84 mm active width at 2.4 mm would produce. At 77° the combined three views saw the sample point just below the tip in 48/48 empty-bed poses, with two or more views in 45/48. Individually C covered 44, E 43 and F 44. For each camera alone to include every projected tip position over the nominal square, aim for at least 87° horizontal on C and 82° on E and F. The rear calculation is limited by the rear corners. Test a ruler perpendicular to the optical axis at 200 mm. A 77° horizontal view sees about 318 mm across, and 87° about 380 mm. Width in the actual capture mode matters more than the advertised diagonal angle. See Focus.csv and Lens checks.csv.

![Illustrative 77 degree image](Nozzle%20views.jpg)

The low views favor the nozzle and exterior walls. They do not provide an elevated top view. The level CAD checks used a 7.95 mm gap. A real part or tilt can hide the tip. The picture with the example 120 × 120 × 100 mm object is a separate optical illustration with the bed lowered.

## Checks and limits

The complete installed STEP contains 87 valid solids. The three station assemblies contain 39 of these, including camera references and fasteners. The other 48 model the retained lighting. Reimported camera components matched the design in volume and centre. The exact overlap check found no positive-volume conflicts in the kit or against the three mounting extrusions. The parked Onshape comparisons in the nonplanar Hybrid V2 configuration showed no contacts involving the new hardware. The toolboard and harness have existing connector contacts.

Local geometry checks estimated 2.24 mm or more to nearby screened fixed parts, about 6.8 mm to the toolhead at the closest sampled front corners and 7.37 mm or more to the moving hose and clip envelopes. The corner samples include the reserved cutter corner as a geometry test only. These are screens with assumed body dimensions. Full travel, other configurations, cable motion, actual temperature, retention, lens adjustment and optical sharpness need cold fit and operating tests. Support the bed independently and check the unpowered travel before operation. The vendor distinguishes stable imaging up to 50 °C from a higher operating rating. Check the local temperature near each camera.

## Files

The single camera STEP uses the lens face as its datum with local positive Z toward the rear. The three assembled STEP files and full kit are in installed coordinates. Source/mounts.py rebuilds the camera-only stations and printable parts with CadQuery. The six-light setup is described in Klipper/Setup.md and is not deployed. The prices in AliExpress.csv are earlier observations before shipping and taxes.

For the three Linux cameras, begin at 1080p30 where available. Check the real modes with python3 commission.py list from the Streaming folder, populate ports.txt from the example and use the existing concurrent capture test before increasing the rear station to 60 fps. No printer configuration, host service or purchasing account was changed by this kit.
''')
dest=out.parent/'R2 250 - ZEMNIO CEF 1080p.zip'
with zipfile.ZipFile(dest,'w',zipfile.ZIP_DEFLATED) as z:
 for p in sorted(out.rglob('*')):
  if p.is_file():z.write(p,p.relative_to(out.parent))
with zipfile.ZipFile(dest) as z:print('zip',len(z.namelist()),z.testzip(),dest.stat().st_size)
