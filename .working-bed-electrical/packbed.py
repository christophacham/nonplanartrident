from pathlib import Path
from zipfile import ZipFile,ZIP_DEFLATED
import csv,shutil,numpy as np
d=Path('../outputs/R2 250/Bed electrical')
d.mkdir(exist_ok=True)
for n in ('29A Bed circuits.csv','29B Bed paths.csv','Sleeve samples.csv'):shutil.copy(n,d/n)
rows=list(csv.DictReader(open('29A Bed circuits.csv')))
trace=list(csv.DictReader(open('29B Bed paths.csv')))
net={r['Wire ID']:r for r in csv.DictReader(open('../.working-bay-review/branch/67 R2 from-to.csv'))}
ids=[r['Wire ID'] for r in rows]
exec('measure='+Path('verifybed.py').read_text().split('measure=')[1].split('def length')[0])
with open(d/'Bed route checks.csv','w',newline='')as f:
 w=csv.writer(f)
 w.writerow(['Bed ID','From','To','Tab 65 continuation','Continues to','Onshape level mm','Onshape saved 15 degrees mm','Onshape 25 degrees and -30 lift mm','Three-pose range mm','Model OD mm','CAD colour','Purpose'])
 for i,r in enumerate(rows):
  k=r['Wire ID'];e=[t['Label']for t in trace if t['ID']==k and t['Frame']=='Bay']
  dest=''
  if e:
   n=net[e[0]]
   assert r['To Ref']==n['From Ref'] and r['To Pin']==n['From Pin']
   dest=n['To Ref']+'/'+n['To Pin']
  w.writerow([k,r['From Ref']+'/'+r['From Pin'],r['To Ref']+'/'+r['To Pin'],e[0] if e else '',dest,*measure[:,i],round(float(np.ptp(measure[:,i])),3),r['Diameter'],r['Color'],next(t['Label']for t in trace if t['ID']==k)])
assert len({(q[p+' Ref'],q[p+' Pin'])for q in rows for p in ['From','To']})==18
url='https://cad.onshape.com/documents/12806493c3a87c66acf6a985/w/3e161f1f36122bea34701aed/e/'
(d/'Read me.md').write_text(f"""# Trident R2 250 · Moving bed harness

[Magnetic lift, tab 20]({url}2f66a79cf1aec021b9964c3c) · [Printer, tab 00]({url}e1fc7d536dc0dd2fdafa8b66) · [Harness features, tab 27]({url}e7108e94a08d22af26c5d24e) · [Bay, tab 65]({url}5baf74732c60b3c338fd693b)

## Trace a circuit

In tab 20, open **Custom tables → R2 Wire data**. Filter the parts by **Bed wire - B**. The bed has its own [connection list in 29A]({url}c3562f442670b8a3b6829b1a) and [coordinate data in 29B]({url}e052b8d7dee1ec9ea748be8e). Keep the file names and column order if updating these tabs. Edit plate waypoints in **R2 Bed wire guides**. **R2 Bed conductors** generates a connected electrical harness with nine individual wire solids. Read the nine indented runs for individual lengths. The grouping row is not a cut length. Use **Show moving sleeve** in the tilting-frame feature to see inside the moving return. The saved bed pose is 15° at 330° with zero centre lift.

Four local leads connect the pad, thermal cutoff, earth lug and three bed-mounted 221-412s. Two thermistor conductors bypass the WAGOs. They run with three power and protective conductors through the rear sleeve. BED references the fixed cable boot and is the shared coordinate boundary with tab 65. It represents five continuous circuit handoffs and introduces no physical connector. The two-port holder is wired. The opposite three-port holder remains an unused option.

[Bed route checks](Bed%20route%20checks.csv) links the bed IDs to A32, A33, A34, B01 and B02. The nine rows supersede the old REFSB01–REFSB15 illustrations for wire counting. The older local whole-printer schedule predates the WAGO and moving-bed changes. Tab 65 retains the bay side of the runs. Do not add the sleeve centreline length again.

## Scope of checks

The final Onshape solid interference check at 15° included 36 bodies. It covered the nine wires, both boots, the sleeve, earth ring, six cable restraints, the three two-port WAGOs and their six closed levers, holder, centre rail, stay, plate, heater, thermal fuse and fasteners. No wire overlap was reported. The earth bolt and thermal-fuse bolt each intersect the plate model. Their hardware was left as supplied. Verify both mounting holes and screw engagement independently. Lever travel and full moving clearances have not been certified.

Onshape regenerated nine solid wires at 0°, 15° and 25° with heading 330°. The first two had zero lift and the last had −30 mm lift. Lengths cover the modeled routes between references. The protective-earth return changes by 8.254 mm across these poses. This is a movement observation only. Use physical harness measurements for slack, termination length and service loops.

The local [sleeve study](Sleeve%20samples.csv) samples the five cores at 99 combinations, including the three CAD checks. It uses a 7.92 mm modeled inside diameter and 8.5 mm outside diameter. The model uses ideal circular jackets, approximated splines and no friction. The minimum sampled gap is about 0.14 mm between wires and 0.18 mm to the inside of the sleeve. The CSV has 99 rows including the repeated level-equivalent orientation where applicable. This is a numerical check of core placement only. It does not test the whole printer’s range, the real cable or the printed end restraints.

The wire table's zero bend-limit entry means that no manufacturer limit has been assigned. Model diameters are insulation envelopes. Colours are CAD identifiers. Protective earth uses the WPE reference. The bay terminal assignments and real heater, cutoff, protective bonding, strain relief, insulation and dynamic bend limits require independent verification before use on a 230 V printer. No chain or mechanical Z-switch lead was added.

## Documentation

[Voron Trident R2 assembly manual](https://raw.githubusercontent.com/VoronDesign/Voron-Trident/main/Manual/Assembly_Manual_Trident.pdf#page=168) shows the thermal cutoff and protective-earth attachment on pages 168–169, the 221-412 mount on pages 172 and 186–187 and the bed circuits on page 243. The moving return is specific to this tilting bed.

[Copymaster's manual index](https://copymaster3d.com/pages/voron-manual) links its Trident entry to [Voron 1.8](https://drive.google.com/file/d/102cL6wblcXcsZ01fNiPplR3CEt1NPihm/view?usp=sharing). Page 103 illustrates the heater and fuse. Page 158 excludes wiring and initial setup. [Voron's Octopus guide](https://docs.vorondesign.com/build/electrical/v1_octopus_wiring.html) is a supplementary board reference.
""".replace(' The CSV has 99 rows including the repeated level-equivalent orientation where applicable.',''))
with ZipFile(d.parent/'R2 250 - Bed electrical.zip','w',ZIP_DEFLATED)as z:
 for p in d.iterdir():z.write(p,'Bed electrical/'+p.name)
with ZipFile(d.parent/'R2 250 - Bed electrical.zip')as z:print(z.testzip(),z.namelist())
