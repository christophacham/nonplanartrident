from clean import *
import numpy as np,csv,json,shutil,re
url='https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/'
grid=np.load('grid.npz'); a=grid['ang']; dz=grid['DZ']; travel=np.load('travels.npy')
touch=np.load('contact.npy')
wall=np.load('warning.npy');beam=np.load('safe.npy'); ih=np.load('headlimits.npy')
counts=np.array([np.sum((x+dz>=-110-1.e-8).all(axis=1)&(x+dz<=90+1.e-8).all(axis=1)) for x in range(-65,66)])
print('poses',counts.sum(),'warning',np.sum(wall<a[:,3]),'contact',len(touch),'saved',wall[1+14*360+330])
with open(dest/'Bed travel.csv','w') as f:
 w=csv.writer(f)
 w.writerow(['Tilt_deg','Downhill_deg','Min_centre_lift_mm','Max_centre_lift_by_stroke_mm','FL_delta_at_zero_mm','FR_delta_at_zero_mm','Rear_delta_at_zero_mm','FL_inward_mm','FR_inward_mm','Rear_inward_mm','X_beam_warning_lift_mm','Beam_contact_lift_mm_if_in_stroke','Centred_head_plane_bound_mm'])
 for j,(t,d,l,h)in enumerate(a):
  w.writerow([int(t),int(d),*np.round([l,h,*dz[j],*travel[j],wall[j]],5),round(beam[j],5) if beam[j]<h-.0001 else '',round(ih[j,0],5)])
np.savetxt(dest/'High corner contacts.csv',touch,delimiter=',',fmt=['%.0f','%.0f','%.3f','%.3f','%.3f','%.3f'],header='Tilt_deg,Heading_deg,Min_lift_mm,Max_lift_by_stroke_mm,First_beam_contact_estimate_mm,Lift_past_contact_mm',comments='')
shutil.copyfile('xy_test.csv',dest/'XY checks.csv')
np.savetxt(dest/'Rear clearance.csv',np.column_stack([np.linspace(-110,90,801),np.load('asbuilt173.npy'),np.load('asbuilt322.npy'),np.load('asbuilt261.npy')]),delimiter=',',fmt='%.5f',header='Rear_station_delta_mm,Cable_gap_mm,Clip_gap_mm,Bond_pad_gap_mm',comments='')
(dest/'Movement check.md').write_text(f"""# Four-wall lift · Main assembly check

[Open the printer]({url}e1fc7d536dc0dd2fdafa8b66) · [Adjust the lift]({url}2f66a79cf1aec021b9964c3c) · [Inspect the movement](Bed%20travel.html)

**The arms clear the tested carriage stroke. The upper bed corners can still reach the gantry.** Main is saved at 15° toward 330° with zero centre lift. The saved pose cleared the tested hardware. The Onshape bed feature now warns if the top sheet reaches the parked X beam envelope. It keeps all three controls and their original travel limits. It cannot limit a physical printer.

## What changed

The existing 109-body lift import now uses the approved four-wall arms, six Ø3 × 70 mm guides, the repositioned 80 mm magnets and three short caps. The 16 bed parts and three groups of 31 carriage parts still move together. Main and accent colors remain connected to the shared print color controls.

The original SHT36 lead crossed the rear arm at level, and the original keeper intersected it lower down. The new [rear cable clip](H2S%20-%20rear%20cable%20clip.3mf) moves the fixed cable centre from X −174 to −165.5 mm at Y 364 mm. Its pad remains centred at X −174, Z −427 on the front of the Eco bracket. The pad footprint is unchanged. The nominal fixed drop joins the straight section at Z −402 and ends at Z −483. The upper moving loop and CPAP hose are unchanged. Route the cable in the offset cradle. This print replaces the original straight rear loom clip only.

## Results

| Check | Result |
|---|---|
| Saved pose | Front left +15.90, front right −37.90 and rear +15.53 mm relative to level |
| Carriage sweep | Each station from −110 through +90 mm. No remaining modeled obstruction of the holders, caps, blocks or nuts in the tested travel |
| Rerouted rear cable and clip | 7.52 mm to the cable and 4.35 mm to the cradle at their closest sampled points. The pad remains fully supported |
| Side blower ducts | The closest front holder gap is only **1.10 mm** at +90 mm station travel. Check both sides in the actual build |
| Lift internals | 2.80 mm minimum sampled post gap and 11.49 mm to the plate stack. Intended ball-to-magnet gap 0.25 mm |
| Tilt and heading | 10,801 orientations, consisting of level plus 1–30° in 1° steps and a full 360° in 1° steps. The controller bounds correspond to {int(counts.sum()):,} whole-millimetre lift combinations on that grid |
| Parked gantry | 58 orientations reach the X extrusion before the top of the permitted carriage travel. All occur at 27–30°, with headings near 210° or 330° |
| XY check | At the saved tilt and lift, all 121 tested positions cleared the rigid head and translated X bridge. At the same tilt and +65 mm lift, 15 of 121 positions intersected the toolhead |

At **30° toward 330°**, the slider and individual carriage limits alone allow about +59.29 mm centre lift. The conservative X-beam box warning begins near +55.05 mm. Mesh contact was found around **+55.28 mm**. I verified the Onshape preview at +54 mm and saw the warning at +58 mm, then restored the original pose. These values describe geometric contact with the parked bridge only. They are not operating targets. Toolhead location changes clearance.

## Evidence and limitations

[Full orientation grid](Bed%20travel.csv) · [Beam contacts](High%20corner%20contacts.csv) · [Rear clearances](Rear%20clearance.csv) · [XY checks](XY%20checks.csv)

The check used an Onshape Main export with the integrated CPAP toolhead and revised truss holders. All 109 moving body bounding boxes matched the 15° installation model within 0.01 mm. I replaced the two affected route meshes with fresh exports of the installed [42 cable and clip]({url}5c9652d234696e826236ec14) and repeated the local clearance check. The rear drop and clip sweep used 801 points at 0.25 mm intervals. Distances are mesh estimates.

The plate-to-carriage tests used all 10,801 poses. Relative clearances are invariant to a common vertical shift. For the stationary model I checked individual Z groups by adaptive vertical subdivision and screened each oriented plate over the continuous allowable height interval with bounds, separating planes and swept boxes. Potential X extrusion contacts were checked against triangles, with first-contact heights refined by bisection. Normal guide-block-to-rail and nut-to-screw engagement were excluded. The warning uses the parked beam's Y band of 201–221 mm and lower face at Z −170 mm. The actual rounded corners give a little more room.

The separate XY grid translated the rigid carriage and bridge in 25 mm steps across a nominal 250 × 250 mm square at ten bed poses. The filament reference was excluded. This screen does not solve every combined XY path, moving cables, belt motion, flexible hose shape, manufacturing tolerance, temperature, forces, magnetic retention or a printed object. The physical machine was not operated. Keep the bed independently supported for cold checks. The open ball seats still require retention and physical validation before powered travel.
""")
read=dest/'Read me.md'
s=read.read_text().replace('These are local CAD and print files. The live Onshape assembly is unchanged.',f'This lift is installed in [Onshape Main]({url}e1fc7d536dc0dd2fdafa8b66). See the [movement check](Movement%20check.md) and [interactive printer](Bed%20travel.html) before fitting parts.')
s=s.replace('All three projects use','All four projects use').replace('Each includes a 4 mm outer brim.', 'Each includes a 4 mm outer brim.')
line='| [Rear cable clip](H2S%20-%20rear%20cable%20clip.3mf) | 1.36 g | 30 min |'
if line not in s:s=s.replace('All four projects use',line+'\n\nAll four projects use').replace('10 h 16 min |\n\n| [Rear','10 h 16 min |\n| [Rear')
s=s.replace('Three short red caps','Three short red caps').replace('Each holder is one connected solid','Each holder is one connected solid')
s=s[:s.index('The final geometry passed')]+'''The [Main assembly movement check](Movement%20check.md) supersedes the earlier mid-stroke screen. Review the upper-corner limits and use the new offset clip with the CPAP cable. The included 42 STEP is installed in printer coordinates.\n\n'''+s[s.index('## Edit or inspect'):]
read.write_text(s)
ref=root/'Read me.md'
s=ref.read_text()
s=s[:s.index('## New lift hardware')]+'''## Installed four-wall lift

[Inspect the assembled printer](Four-wall%20truss%20arms/Bed%20travel.html) · [Movement and clearance report](Four-wall%20truss%20arms/Movement%20check.md) · [Print guide](Four-wall%20truss%20arms/Read%20me.md) · [Current lift and cable clip package](R2%20four-wall%20truss%20arms%20-%20H2S.zip)

Use **Four-wall truss arms** for the installed lift and offset rear clip. Main retains a single editable lift in tab 20 with the pose in tab 21. Tab 42 has the matching fixed cable drop and offset clip. The original V8 rear clip and long-arm print files are superseded. The four H2S projects all use four walls, 0.20 mm layers and 0% sparse infill.

''' +s[s.index('The R2 front lead-screw centres'):]
s=s.replace('Ø3 × 110 guide rods','Ø3 × 70 guide rods').replace('The new rear arm wraps','The rear arm wraps')
s=s[:s.index('Print the rod and magnet gauge')]+'''Print the two interface samples first. Fit the offset cable cradle to the existing bond-pad position on the Eco bracket. Check actual T8 barrel and insert fit before attempting a complete cold assembly.

'''+s[s.index('## Cooling and bay changes'):]
s=s[:s.index('## Verification and limits')]+'''## Verification and limits

The [full check](Four-wall%20truss%20arms/Movement%20check.md) covered 10,801 bed orientations and the carriage limits. The saved pose cleared the tested hardware. Some high-lift 27–30° poses can hit the X extrusion. An Onshape warning identifies the parked beam envelope. Moving the toolhead changes the allowable height. Check the actual route and use independent support for bench testing.

''' +s[s.index('The Onshape check of the working chassis'):]
s=s.replace('The Onshape check of the working chassis','An earlier Onshape check of the working chassis')
s=s[:s.index('The fit pack includes')]+'''Use **Four-wall truss arms/Source/build.py** for the printable geometry. **Source/r2.py** rebuilds the current lift assemblies from that design. **Source/study.py** is a narrower mid-stroke regression check. Its outputs are separate from the installed printer report. **Source/twin.py** handles the original duct geometry. The tools use CadQuery 2.8, NumPy, SciPy, trimesh and python-fcl. '''+s[s.index('The official [Voron Trident R2 release]'):]
s=s.replace('The separate 42 tab keeps','The current clip offsets the rear cable by 8.5 mm from the V8 reference. The separate 42 tab keeps').replace('The solver uses the level bounding boxes','The upper-corner warning uses the X beam in its saved position. The solver uses the level bounding boxes')
ref.write_text(s)
