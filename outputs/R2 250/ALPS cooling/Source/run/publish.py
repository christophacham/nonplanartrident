from report import *
import shutil
trials={'F':'Variant F - high flow','I':'Variant I - wider outlets','J':'Variant J - balanced'}
names=['Standard']+['Cone'+i for i in 'ABCDEFGHIJ']+['MatchF','MatchI','MatchJ']
rows,maps=collect(names);save(rows)
obj={r['name']:r for r in rows}
for t in 'IJF':
 if ('Match'+t,80) not in maps or ('Cone'+t,160) not in maps:continue
 plot(rows,maps,'Cone'+t);plot(rows,maps,'Match'+t,True)
 for f in ('Air speed comparison.png','Similar pressure.png'):
  shutil.copy2(D/f,D/trials[t]/f)
r90=obj['Standard']
def row(case):
 d=obj[case]
 return '| %s | %.2f | %.1f | %.2f | %.2f | %.2f | %.2f |'%(case.replace('Standard','V9').replace('Cone','').replace('Match','Reduced '),d['net'],d['Ptotal'],d['mean'],d['weakest'],d['Front'],d['Rear'])
print('\n'.join(row(n)for n in names),flush=True)
hdr='''| Duct | Net L/min | Total Pa | Mean | Weakest | Front | Rear |
|:--|--:|--:|--:|--:|--:|--:|'''
text=f"""# Split CPAP ducts for the R2 HeatCore 4 ALPS

**F delivers the strongest minimum sector at 110 L/min among the curved candidates tested. J requires less pressure for the same flow.** Compare the lower-flow runs before choosing. The results describe air speed around the tip. The models have no heat transfer, extrusion or print quality calculation.

[Same flow](Air%20speed%20comparison.png) · [Similar pressure](Similar%20pressure.png) · [All checkpoints](Flow%20results.csv) · [Fork check](Manifold.csv)

## Air speed at fixed flow

The model imposes 55 L/min on each vertical branch. The table shows air speed in m/s in a 2–4 mm radius ring around the nozzle, 0.55 mm above a level surface. Each of eight 45° sectors contributes equally to the mean. The weakest value is the lowest of those eight sector averages. The front of the printer faces −Y. Pressure is relative to the open boundaries and includes dynamic pressure. The reference station is 3 mm below the individual branch inlets.

{hdr}
{row('Standard')}
{row('ConeF')}
{row('ConeJ')}
{row('ConeI')}

The numbered comparison model for V9 used these earlier ducts on a different head. This study uses the HC4 metal and sock meshes for every case and removes the shared upper manifold from the controlled comparison. Use this rerun of V9 as the baseline.

## Similar inlet pressure

The starting pressure target is the V9 solution near 245 Pa. For each new outlet, the 110 L/min pressure estimate at iteration 80 set a reduced flow using the power law Q₂/Q₁ = (P₂/P₁)^(1/1.95). Each reduced-flow result is a separate solve initialized from the scaled iteration-80 fields. The pressures in the table are the values the solver returned. These are approximate pressure matches with small flow imbalances. There is no measured blower curve.

{hdr}
{row('Standard')}
{row('MatchF')}
{row('MatchJ')}
{row('MatchI')}

**At similar branch pressure the V9 benchmark retains the strongest minimum sector.** Choosing F requires more available pressure. J is the lower-loss alternative to F, with comparable nonplanar reach. The hose, upstream splitter and machine electronics will determine actual operating flow. Check the installed flow and pressure before drawing conclusions about print cooling.

## CAD and motion

The tip-coordinate STEPs use a common tip at (0, 0, 0) in millimetres. The R2 coordinate copies are translated by (−195, 153.251, −215.45). Use either frame. The duct pair STEP holds the finished branch shells and pilot holes. The internal-air files are negatives for analysis. Complete air path includes the ideal sealed rear fork and both branches in a single solid. The STL files are assembly-oriented reference meshes. Slicing and physical fit remain outstanding.

| Branch | Nominal outlet profile per side | Duct contact angle | Combined limit with 0.20 mm vertical gap | HC4 gap during extraction | Hardware gap |
|:--|:--|--:|--:|--:|--:|
| F | 3.00 × 14.20 mm | 30.69° | 28.67° | 6.68 mm | 4.12 mm |
| J | 3.42 × 15.50 mm | 29.46° | 28.67° | 6.68 mm | 4.12 mm |
| I | 3.56 × 16.10 mm | 30.67° | 28.67° | 6.68 mm | 4.12 mm |

These are mirrored curved slots with clipped corners. The nominal width and arc-length parameters describe the outlet profiles before curvature. The opening stays clear between the two sides. Every 0.25 mm of a 60 mm straight withdrawal was checked against the cartridge mesh. The old rack column in the withdrawal CSV is a separate study with the earlier dock. Recheck the integrated rack separately. Nozzle contact angles use the 0.75 mm project rim, computed as min atan2(z, r − 0.75) at mesh vertices with r > 0.7501 and z ≥ 0.003 mm. The separate 0.20 mm column includes the nozzle flats and uses min atan2(z + 0.20, r). Whole-machine tilt, layer height, dynamic deflection and thermal expansion remain separate checks.

The upper sockets are 12.30 × 12.35 mm across the flats with 2.66 mm corner cuts. The octagonal passage is 9.80 × 9.95 mm. Each branch has two 4.4 mm diameter blind pilots with a 4.55 mm depth at x = ±20.8, y = 14.6 and z = 39 and 60 mm. The design uses M3 inserts with a nominal 5 × 4 mm body. Verify actual insert dimensions and thread engagement. Inspect the seal where the fork meets the duct. The M3 inserts have intentional interference with their pilot holes.

## Method and limits

OpenFOAM v1912, steady incompressible simpleFoam, k–ω SST, upwind convection, air density 1.20 kg/m³, kinematic viscosity 1.50 × 10⁻⁵ m²/s, 7% inlet turbulence. The duct and bed are no-slip. Ambient boundaries have zero gauge pressure. The tip is 0.20 mm above the bed. Air speed uses 81 area-spaced radii and 480 angular samples by trilinear interpolation. Pressure is a flux-weighted section average. The model uses a nominal aperture and perfect inlet seals. It includes the nearby nozzle, heater, metal block, silicone sock, a simplified back wall and the lower duct walls. It excludes mounting pads above the exterior domain, nearby items outside the 26 mm-high discharge zone, strain-relief leads, chamber airflow and leakage.

The comparison uses a nonuniform Cartesian grid with stepped walls, approximately 0.36 mm XY spacing close to the nozzle and coarser cells in the air passages. The 110 L/min cases ran for 160 iterations. Reduced-flow cases ran for 80 additional iterations. Check the last two snapshots in Flow results.csv for drift. No mesh-independence study was performed. The finite-volume checks reported Mesh OK, with non-manifold points on stepped boundary surfaces. Differences of a few tenths of a metre per second can be sensitive to grid resolution and solver iteration. Use the estimates to select candidates for bench tests.

The rear fork was solved on a separate 80,949-cell grid at 110 L/min. The inlet has a short straight extension. With both outlet pressures fixed equally, the branch split at 160 iterations was 55.285 and 54.712 L/min. The modeled total pressure loss was 53.12 Pa between y = 44.5 and z = 100.6 mm sections. The isolated fork and outlet results do not account for their interaction.

## Reproduction

The OpenFOAM folder contains separate ZIP archives with the mesh, initial and final fields, checkMesh and solver logs and Python postprocessing. The derivation scripts in Source reference this local project’s geometry. The CAD source is based on the existing project’s spline-loft method. Mellow’s [HeatCore 4 and ALPS](https://github.com/Mellow-3D/HeatCore-4/blob/5fef6c1822361e9131c49b01a0e6fbee995dbe21/HeatCore%204%20and%20ALPS.stp) was the hotend reference. This open-front geometry is an independent design.
"""
(D/'Read me.md').write_text(text)
