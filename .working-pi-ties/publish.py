from pathlib import Path
import zipfile as zp,shutil,json,re,trimesh as tr
from urllib.parse import unquote
root=Path('../outputs/R2 250')
dest=root/'Curved front'
kit=Path('kit')
s=Path('../.working-fascia/build/rimpack/Read me.md').read_text()
s=s.replace('## Print the front with its rear face on the plate','''## Two internal ties for the Pi

The skirt has two curved tie passages in the existing USB rest. Each secures two leads up to 5 mm in diameter. Both ends feed from the inside. The openings are 4.8 × 2.5 mm with 0.35 mm edge rounds. The front face, rear print rim, clip recess, corner pieces and pads retain their shape. Reprint **only the curved front** if the other parts are already fitted.

![Slot pairs, internal path, and cable placement before tightening](Pi%20ties.png)

Try the [H2S threading sample](H2S%20-%20Pi%20tie%20test.3mf) first. It reproduces both passages in a 41 mm strip at the same angle and layer height as the front. It uses an estimated 3.7 g of ASA and 36 minutes including setup. The [sample STL](Pi%20ties%20-%20threading%20test.stl) has the flat rear end down. Confirm that the actual tie tail turns through the passage without catching. If the tip is stiff, give it a gentle curve before feeding. The [cutaway](Tie%20section.png) illustrates the return path.

## Print the front with its rear face on the plate''')
s=s.replace('The USB rest and outer profile stay in place.', 'The USB rest keeps its outer profile. Both passages stop short of the print face.').replace('10 h 39 min, 203 g','10 h 41 min, 204 g').replace('| Generated supports | Off |','| Generated supports | Off |\n| Bridge angle | 88° with the part rotated 42.5° |')
s=s.replace('Bambu Studio 02.09.02.65 completed','Keep the bridge angle paired with the supplied orientation. Bambu Studio’s automatic setting spanned about 19.0 mm along the longer passage. At 88°, the longest unsupported portion of a bridge over either new passage measured 4.4 mm. The G-code check found approximately 0.30 mm of nominal minimum clearance between the modeled tie path and extrusion widths through both tunnels. Actual sag and shrinkage are untested.\n\nBambu Studio 02.09.02.65 completed')
s=s.replace('3. Seat the screen and Pi, plug in the four leads and lay them in from the rear. Let the bundle rest on the lower rail and secure it to the existing deck tie points. Leave slack for servicing and check the real bend radii and underside clearance. The colored paths below stop inside the bay.', '''3. Before fitting the Pi, feed one flexible tie through each pair of openings at the same depth. Push the tail down one opening so it comes back up through the other. Keep both loops open.
4. Fit the Pi and display, then plug in and lay the four leads in from the open back. Place the two leads closest to the screen in one loop and the other two in the second. In the [fit preview](USB%20guide.png), the pairs are blue with amber and green with red. The colors illustrate the routing.
5. Keep both locks accessible inside the bay and away from the connector bodies. Close the loops just enough to keep the leads on the rest without squeezing the jackets or pulling on the plugs. Leave slack for service and secure the onward runs to the deck. The modeled leads stop inside the bay.''')
s=s.replace('Onshape found no interference between the revised front, the two corners and the two pads.', 'The latest exported front cleared both corner bodies and both pads in a local mesh check.')
s=s.replace('Local solid checks found no overlap of the revised skirt with the modeled display, Pi, deck, nearby bay equipment or frame parts checked.', '''Both curved 3.6 × 1.4 mm tie paths cleared the skirt and the four nominal cables in the tab 52 export before tightening. The middle leads are close, so pre-thread the ties. The closest jacket clearance to the rest is about 0.11 mm. Two display mounting contacts were unchanged from the preceding export, with computed mesh overlap below 0.00011 mm³ each. The fit models exclude tie heads, jacket compression, tightening loads and print tolerances.''')
s=s.replace('[51A]', '**R2 Pi cable tie slots 1** in 51 controls the clear width. The default is 4.8 mm. [51C Pi cable ties](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/dea70ebe0159cacb52609735) contains both return paths. [52 Display and Pi](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/d4ec93d0a7e0996234254813) contains the four 5 mm cable references.\n\n[51A]').replace('builds the final geometry','builds the curved front before the tie slots').replace('All six STLs','All seven STLs')
(kit/'Read me.md').write_text(s)
for href in re.findall(r'\]\(([^)]+)\)',s):
 if not href.startswith('https:'):assert (kit/unquote(href)).is_file(),href
for tag,filename in [('slice88','H2S - curved front.3mf'),('finalE','H2S - Pi tie test.3mf')]:
 f=kit/filename
 with zp.ZipFile(f) as z:
  assert z.testzip()==None and not any(i.endswith('.gcode') for i in z.namelist())
  config=json.loads(z.read('Metadata/project_settings.config'))
  assert float(config['bridge_angle'])==88 and config['enable_support']=='0'
  print(filename,config['printer_model'],config['filament_type'],config['wall_loops'],config['brim_width'])
 r=json.loads((Path(tag)/'result.json').read_text())
 p=r['sliced_plates'][0]
 assert r['return_code']==0 and not p['warning_message'] and p['times']['support_toolpath_time']==0 and 'Support' not in p['feature_type_times']
assert (kit/'H2S - curved front.3mf').read_bytes()==Path('slice88/project.3mf').read_bytes()
for n in kit.glob('*.stl'):
 m=tr.load(n);assert m.is_volume and len(m.split())==1,n
print('Files checked',len(list(kit.iterdir())))
assert 'PASS' in Path('more.log').read_text()
archive=Path('R2 curved front - H2S.zip')
with zp.ZipFile(archive,'w',zp.ZIP_DEFLATED,compresslevel=6) as z:
 for f in sorted(kit.iterdir()):z.write(f,'R2 curved front/'+f.name)
with zp.ZipFile(archive) as z:assert z.testzip() is None and len(z.namelist())==len(list(kit.iterdir()))
for f in kit.iterdir():
 if (dest/f.name).exists() and f.read_bytes()==(dest/f.name).read_bytes():continue
 shutil.copy2(f,dest/f.name)
shutil.copy2(archive,root/archive.name)
guide=root/'Read me.md';g=guide.read_text()
key='51B is the imported base. The display and cable references remain in 52.'
entry='51B is the imported base. [51C](https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/dea70ebe0159cacb52609735) cuts two recessed Pi cable tie passages for the four USB leads. The [threading sample](Curved%20front/H2S%20-%20Pi%20tie%20test.3mf) and the full front use the same 88° bridge angle. The display and cable references remain in 52.'
if key in g:guide.write_text(g.replace(key,entry,1))
assert entry in guide.read_text()
with zp.ZipFile(root/archive.name) as z:
 assert z.testzip() is None
 for f in kit.iterdir():assert f.read_bytes()==(dest/f.name).read_bytes()==z.read('R2 curved front/'+f.name)
print('PASS',archive.stat().st_size,dest.resolve())
