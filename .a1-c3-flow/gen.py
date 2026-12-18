"""A1 mini + purple C3 v3 part-cooling case for OpenFOAM v1912 simpleFoam.

usage: gen.py CASE {bare|sock} DUTY {fine|base} [ITER]

Geometry comes from the Onshape export 'A1 mini - Clearance cones parts'
(geometry/cones). The C3 group and the Stock hotend group share a frame, the
Stock group sits +120 mm in X. Everything is moved so the nozzle tip is the
origin. Lengths in mm here, the OpenFOAM mesh is in metres.

Inlet: the Sunon 5015 discharge mouth (Z = 35.56 mm above the tip, facing
down). The blower body is a solid block above that plane. The inlet uses
fanPressure with a linear fan curve scaled by duty (fan laws, rpm ~ duty).
Sides and top of the domain are ambient (total pressure 0). The print surface
is a flat no-slip wall 0.2 mm below the tip.
"""
import sys, json, struct
from pathlib import Path
import numpy as np, trimesh as tm, scipy.ndimage as nd
here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent / '.alps-cooling/run'))
from stencil import vox

name, variant, duty, res = sys.argv[1], sys.argv[2], float(sys.argv[3]), sys.argv[4]
iters = int(sys.argv[5]) if len(sys.argv) > 5 else 600
G = here / 'geometry/cones/A1 mini - Clearance cones parts - '
TIP = np.array([30.624, 99.799, 263.2])
GAP = 0.2

# ---- fan: Sunon MF50152VX-1L01C-Q99, 24 V, 6000 rpm, 4.8 CFM free air.
# No static pressure figure published; 230 Pa assumed (12 V MF50151VX: 241 Pa at 6000 rpm).
QMAX = 4.8 * 0.000471947  # m3/s
PMAX = 230.0               # Pa
s = duty / 100.0
fan = dict(duty=duty, qmax=QMAX * s, pmax=PMAX * s * s)

# ---- grid (mm, relative to tip)
def edges(start, segs, k=1.0):
    e = [start]
    for end, step in segs:
        n = max(1, int(round((end - e[-1]) / (step * k))))
        e += list(np.linspace(e[-1], end, n + 1)[1:])
    return np.array(e)
k = 1.0 if res == 'fine' else 1.45
x = edges(-46, [(-34, 1.2), (-28, .6), (-6, .4), (6, .2), (30, .4), (36, .6), (48, 1.2)], k)
y = edges(-48, [(-40, .8), (-6, .4), (6, .2), (24, .4), (32, .8), (48, 1.6)], k)
z = edges(-GAP, [(.6, .1), (2.0, .2), (5.0, .3), (38.2, .4)], 1.0 if k == 1 else 1.3)
mid = lambda a: .5 * (a[1:] + a[:-1])
X, Y, Z = np.ix_(mid(x), mid(y), mid(z))
nx, ny, nz = len(x) - 1, len(y) - 1, len(z) - 1
print('grid', nx, ny, nz, nx * ny * nz, flush=True)

# ---- fine voxel union of all solids
H = 0.1
fx = np.arange(x[0] + H / 2, x[-1], H); fy = np.arange(y[0] + H / 2, y[-1], H); fz = np.arange(z[0] + H / 2, z[-1], H)
solid = np.zeros((len(fx), len(fy), len(fz)), bool)
parts = ['C3 sock - Purple C3 v3', 'C3 sock - 5015 housing']
hot = ['Nozzle', 'Heater', 'Nozzleholder', 'Hotendholder', 'Heatsink', 'Rubber_Piece', 'Clamp', 'Clip',
       'Toolhead Block', 'Hotend Fan Housing', 'Extruder Module', 'Extruder Front Cover', 'Extruder Spinner Window']
if variant == 'sock': hot.append('Silicone_Sock')
used = []
for p in parts + ['Stock - ' + h for h in hot]:
    f = Path(str(G) + p + '.stl')
    if not f.exists(): print('missing', p); continue
    m = tm.load(f); m.apply_translation(-TIP - ([120, 0, 0] if p.startswith('Stock') else 0))
    ix = [np.searchsorted(a, b - H) for a, b in zip((fx, fy, fz), m.bounds[0])]
    jx = [np.searchsorted(a, b + H) for a, b in zip((fx, fy, fz), m.bounds[1])]
    if any(j <= i for i, j in zip(ix, jx)): continue
    sl = tuple(slice(i, j) for i, j in zip(ix, jx))
    solid[sl] |= vox(m, fx[sl[0]], fy[sl[1]], fz[sl[2]]) > 0
    used.append(p)
print('parts', len(used), used, flush=True)

def reduce(a, ax, e, c):
    idx = np.searchsorted(c, e[:-1])
    return np.add.reduceat(a, idx, axis=ax)
cnt = solid.astype(np.uint16)
for ax, (e, c) in enumerate(zip((x, y, z), (fx, fy, fz))): cnt = reduce(cnt, ax, e, c)
tot = np.ones(1, np.uint16)
n = [np.diff(np.searchsorted(c, e)) for e, c in zip((x, y, z), (fx, fy, fz))]
tot = n[0][:, None, None] * n[1][None, :, None] * n[2][None, None, :]
frac = cnt / tot
cellsolid = frac >= 0.5

# blower body above its discharge plane
BX = np.array([5.96, 57.70]) - TIP[0]; BY = np.array([67.75, 83.05]) - TIP[1]; BZ = 298.76 - TIP[2]
W = 1.14
box = (X > BX[0]) & (X < BX[1]) & (Y > BY[0]) & (Y < BY[1]) & (Z > BZ)
# The C3 outlet socket is larger than the 5015 mouth and the tray is open-topped: in the CAD a ~1.2 mm gap
# runs up the front of the blower to the tray rim ~50 mm higher. The domain stops at 38 mm, which would turn
# that gap into a short vent, so the tray is treated as sealed above the mouth plane (blower seated in tray).
tray = (X > -27.5) & (X < 29.5) & (Y > -37.5) & (Y < -9.0) & (Z > BZ)
cellsolid |= box | tray
mouth = (X > BX[0] + W) & (X < 26.10 - TIP[0] - W) & (Y > BY[0] + W) & (Y < BY[1] - W)

fluid = ~cellsolid
lb, ncomp = nd.label(fluid)
edge_lab = np.unique(np.r_[lb[0].ravel(), lb[-1].ravel(), lb[:, 0].ravel(), lb[:, -1].ravel(), lb[:, :, -1].ravel()])
keep = np.isin(lb, edge_lab[edge_lab > 0])
print('components', ncomp, 'fluid', fluid.sum(), 'kept', keep.sum(), flush=True)
fluid = keep

# ---- leak check: fluid-fluid neighbours whose centre-to-centre segment crosses fine solid
fc = [np.clip(np.searchsorted(c, mid(e)) , 0, len(c) - 1) for e, c in zip((x, y, z), (fx, fy, fz))]
leaks = []
for ax in range(3):
    a = [slice(None)] * 3; b = [slice(None)] * 3; a[ax] = slice(0, -1); b[ax] = slice(1, None)
    pair = fluid[tuple(a)] & fluid[tuple(b)]
    ii = np.argwhere(pair)
    c0 = fc[ax][ii[:, ax]]; c1 = fc[ax][ii[:, ax] + 1]
    o = [fc[i][ii[:, i]] if i != ax else None for i in range(3)]
    hit = np.zeros(len(ii), bool)
    span = int((c1 - c0).max())
    for t in range(span + 1):
        q = np.minimum(c0 + t, c1)
        idx = [q if i == ax else o[i] for i in range(3)]
        hit |= solid[idx[0], idx[1], idx[2]]
    leaks.append(ii[hit])
nleak = sum(len(l) for l in leaks)
print('leak faces', nleak, flush=True)
if nleak:
    allp = np.vstack(leaks); cen = np.c_[mid(x)[allp[:, 0]], mid(y)[allp[:, 1]], mid(z)[allp[:, 2]]]
    np.savetxt(here / f'{name}.leaks.txt', cen, fmt='%.2f')
    # close them: make the cell with the larger solid fraction solid
    for ax, l in enumerate(leaks):
        if not len(l): continue
        l2 = l.copy(); l2[:, ax] += 1
        f0 = frac[tuple(l.T)]; f1 = frac[tuple(l2.T)]
        pick = np.where((f0 >= f1)[:, None], l, l2)
        fluid[tuple(pick.T)] = False
    lb, _ = nd.label(fluid)
    edge_lab = np.unique(np.r_[lb[0].ravel(), lb[-1].ravel(), lb[:, 0].ravel(), lb[:, -1].ravel(), lb[:, :, -1].ravel()])
    fluid = np.isin(lb, edge_lab[edge_lab > 0])

# ---- bypass check: from the fan mouth, can air reach the open boundary while staying above the slot lips?
zc_ = mid(z); inl0 = fluid & np.roll(box, -1, axis=2) & mouth
allow = fluid & (zc_[None, None, :] > 17.0)
lb2, _ = nd.label(allow); ids = np.unique(lb2[inl0 & allow]); ids = ids[ids > 0]; reg = np.isin(lb2, ids)
bypass = int(reg[:, :, -1].sum() + reg[0].sum() + reg[-1].sum() + reg[:, 0].sum() + reg[:, -1].sum())
print('open-boundary cells reachable from the mouth above Z=17 (front-left mouth overhang):', bypass, flush=True)

# ---- polyMesh (binary)
path = here / 'run' / name
for sub in ['constant/polyMesh', 'system', '0']: (path / sub).mkdir(parents=True, exist_ok=True)
dims = np.array(fluid.shape)
c = np.full(dims, -1, np.int64); c[fluid] = np.arange(fluid.sum())
v = np.arange(np.prod(dims + 1)).reshape(dims + 1)
P = np.stack(np.meshgrid(x, y, z, indexing='ij'), -1) * 1e-3
inletmask = fluid & np.roll(box, -1, axis=2) & mouth  # fluid cell whose upper neighbour is the blower block
inletmask[:, :, -1] = False
F = []; O = []; D = []; B = {'inlet': [], 'ambient': [], 'walls': [], 'bed': []}
for axis in range(3):
    perm = (axis, (axis + 1) % 3, (axis + 2) % 3)
    q = v.transpose(perm); cells = c.transpose(perm)
    fs = np.stack([q[:, :-1, :-1], q[:, 1:, :-1], q[:, 1:, 1:], q[:, :-1, 1:]], -1)
    a, b = cells[:-1], cells[1:]; midf = fs[1:-1]
    kk = (a != -1) & (b != -1)
    O.append(a[kk]); D.append(b[kk]); F.append(midf[kk])
    inl = inletmask.transpose(perm)[:-1] if axis == 2 else None
    for A, C, faces, lower in [(a, b, midf, True), (b, a, midf[..., ::-1], False)]:
        m = (A != -1) & (C == -1)
        if axis == 2 and lower:
            mi = m & inl
            B['inlet'].append((A[mi], faces[mi])); m = m & ~mi
        B['walls'].append((A[m], faces[m]))
    for j, faces in [(0, fs[0, :, :, ::-1]), (-1, fs[-1])]:
        A = cells[j]; m = A != -1
        key = 'bed' if (axis == 2 and j == 0) else 'ambient'
        B[key].append((A[m], faces[m]))
o = np.concatenate(O); nb = np.concatenate(D); f = np.concatenate(F)
ind = np.lexsort((nb, o)); o = o[ind]; nb = nb[ind]; f = f[ind]
nint = len(o); bc = []
for key, pairs in B.items():
    w0 = len(o)
    f = np.vstack([f] + [u[1] for u in pairs]); o = np.concatenate([o] + [u[0] for u in pairs])
    bc.append((key, 'wall' if key in ('walls', 'bed') else 'patch', len(o) - w0, w0))
usedp = np.bincount(f.ravel(), minlength=v.size) > 0
remap = (usedp.cumsum() - 1)
f = remap[f]
pts = P.reshape(-1, 3)[usedp]

def hdr(cl, obj, extra=''):
    return ('FoamFile\n{\n version 2.0;\n format binary;\n arch "LSB;label=32;scalar=64";\n class %s;\n location "constant/polyMesh";\n object %s;\n%s}\n\n' % (cl, obj, extra)).encode()
def wlist(fn, cl, arr, dtype, extra=''):
    arr = np.ascontiguousarray(arr, dtype=dtype)
    with open(path / 'constant/polyMesh' / fn, 'wb') as h:
        h.write(hdr(cl, fn, extra)); h.write(b'%d\n(' % (arr.shape[0])); h.write(arr.tobytes()); h.write(b')\n')
note = ' note "nPoints:%d nCells:%d nFaces:%d nInternalFaces:%d";\n' % (len(pts), fluid.sum(), len(f), nint)
wlist('points', 'vectorField', pts, '<f8')
wlist('owner', 'labelList', o, '<i4', note)
wlist('neighbour', 'labelList', nb, '<i4', note)
with open(path / 'constant/polyMesh/faces', 'wb') as h:
    h.write(hdr('faceCompactList', 'faces'))
    off = np.arange(0, 4 * len(f) + 1, 4, dtype='<i4')
    h.write(b'%d\n(' % len(off)); h.write(off.tobytes()); h.write(b')\n\n')
    h.write(b'%d\n(' % f.size); h.write(f.astype('<i4').ravel().tobytes()); h.write(b')\n')
with open(path / 'constant/polyMesh/boundary', 'w') as h:
    h.write(hdr('polyBoundaryMesh', 'boundary').decode().replace('binary', 'ascii'))
    h.write('%d\n(\n' % len(bc))
    for key, typ, nF, sF in bc: h.write('%s\n{\n type %s;\n nFaces %d;\n startFace %d;\n}\n' % (key, typ, nF, sF))
    h.write(')\n')

# ---- fields and dictionaries
def save(fn, body, cl='dictionary'):
    loc = fn.split('/')[0]
    (path / fn).write_text('FoamFile\n{\n version 2.0;\n format ascii;\n class %s;\n location "%s";\n object %s;\n}\n\n%s\n' % (cl, loc, Path(fn).name, body))
rho = 1.2
qs = np.linspace(0, fan['qmax'], 11); ps = fan['pmax'] * (1 - qs / fan['qmax']) / rho
(path / 'constant/fanCurve').write_text('(\n' + '\n'.join('(%.6e %.6e)' % t for t in zip(qs, ps)) + '\n)\n')
ain = (np.diff(x)[:, None] * np.diff(y)[None, :] * inletmask.any(2)).sum()
U0 = fan['qmax'] * .6 / (ain * 1e-6)
kin = 1.5 * (0.05 * U0) ** 2; om = kin ** .5 / (0.09 ** .25 * 0.001)
def fld(n, dim, ival, bcs, typ='Scalar'):
    body = 'dimensions [%s];\ninternalField %s;\nboundaryField\n{\n' % (dim, ival)
    for key, val in bcs.items(): body += ' %s { %s }\n' % (key, val)
    save('0/' + n, body + '}', 'vol' + typ + 'Field')
fld('p', '0 2 -2 0 0 0 0', 'uniform 0', dict(
    inlet='type fanPressure; file "$FOAM_CASE/constant/fanCurve"; outOfBounds clamp; direction in; p0 uniform 0; value uniform 0;',
    ambient='type totalPressure; p0 uniform 0; value uniform 0;', walls='type zeroGradient;', bed='type zeroGradient;'))
fld('U', '0 1 -1 0 0 0 0', 'uniform (0 0 0)', dict(
    inlet='type pressureInletOutletVelocity; value uniform (0 0 0);',
    ambient='type pressureInletOutletVelocity; value uniform (0 0 0);', walls='type noSlip;', bed='type noSlip;'), 'Vector')
ka = 1e-4; oa = 10.
fld('k', '0 2 -2 0 0 0 0', 'uniform %g' % ka, dict(
    inlet='type turbulentIntensityKineticEnergyInlet; intensity 0.05; value uniform %g;' % kin,
    ambient='type inletOutlet; inletValue uniform %g; value uniform %g;' % (ka, ka),
    walls='type kqRWallFunction; value uniform %g;' % ka, bed='type kqRWallFunction; value uniform %g;' % ka))
fld('omega', '0 0 -1 0 0 0 0', 'uniform %g' % oa, dict(
    inlet='type turbulentMixingLengthFrequencyInlet; mixingLength 0.001; value uniform %g;' % om,
    ambient='type inletOutlet; inletValue uniform %g; value uniform %g;' % (oa, oa),
    walls='type omegaWallFunction; value uniform %g;' % oa, bed='type omegaWallFunction; value uniform %g;' % oa))
fld('nut', '0 2 -1 0 0 0 0', 'uniform 0', dict(inlet='type calculated; value uniform 0;', ambient='type calculated; value uniform 0;',
    walls='type nutkWallFunction; value uniform 0;', bed='type nutkWallFunction; value uniform 0;'))
save('constant/transportProperties', 'transportModel Newtonian;\nnu [0 2 -1 0 0 0 0] 1.5e-05;')
save('constant/turbulenceProperties', 'simulationType RAS;\nRAS { RASModel kOmegaSST; turbulence on; printCoeffs on; }')
save('system/controlDict', '''application simpleFoam; startFrom latestTime; startTime 0; stopAt endTime;
endTime %d; deltaT 1; writeControl timeStep; writeInterval 100; purgeWrite 2; writeFormat binary; writePrecision 8;
writeCompression off; timeFormat general; timePrecision 6; runTimeModifiable true;
functions
{
 flows { type surfaceFieldValue; libs ("libfieldFunctionObjects.so"); writeControl timeStep; writeInterval 10;
   log true; writeFields false; regionType patch; name inlet; operation sum; fields (phi); }
 amb { type surfaceFieldValue; libs ("libfieldFunctionObjects.so"); writeControl timeStep; writeInterval 10;
   log true; writeFields false; regionType patch; name ambient; operation sum; fields (phi); }
 pin { type surfaceFieldValue; libs ("libfieldFunctionObjects.so"); writeControl timeStep; writeInterval 10;
   log true; writeFields false; regionType patch; name inlet; operation areaAverage; fields (p); }
}''' % iters)
save('system/fvSchemes', '''ddtSchemes { default steadyState; }
gradSchemes { default cellLimited Gauss linear 1; }
divSchemes { default none; div(phi,U) bounded Gauss linearUpwind grad(U); div(phi,k) bounded Gauss upwind;
 div(phi,omega) bounded Gauss upwind; div((nuEff*dev2(T(grad(U))))) Gauss linear; }
laplacianSchemes { default Gauss linear uncorrected; }
interpolationSchemes { default linear; }
snGradSchemes { default uncorrected; }
wallDist { method meshWave; }''')
save('system/fvSolution', '''solvers {
p { solver GAMG; tolerance 1e-7; relTol 0.05; smoother GaussSeidel; cacheAgglomeration true; agglomerator faceAreaPair; nCellsInCoarsestLevel 50; mergeLevels 1; }
"(U|k|omega)" { solver smoothSolver; smoother symGaussSeidel; tolerance 1e-8; relTol 0.1; nSweeps 1; }
}
SIMPLE { nNonOrthogonalCorrectors 0; consistent no; residualControl { p 1e-5; U 1e-6; "(k|omega)" 1e-6; } }
relaxationFactors { equations { U 0.5; k 0.5; omega 0.5; } fields { p 0.2; } }''')
save('system/decomposeParDict', 'numberOfSubdomains 10;\nmethod scotch;')
np.savez_compressed(path / 'mesh.npz', x=x, y=y, z=z, fluid=fluid, inlet=inletmask, frac=frac.astype(np.float32))
meta = dict(case=name, variant=variant, res=res, cells=int(fluid.sum()), inlet_area_mm2=float(ain), fan=fan,
            fan_assumption='linear curve, 4.8 CFM free air and 230 Pa (assumed) at 100%, flow ~ duty, pressure ~ duty^2',
            leaks_closed=int(nleak), bypass_boundary_cells=bypass, parts=used, gap_mm=GAP)
(path / 'meta.json').write_text(json.dumps(meta, indent=1))
print(json.dumps(meta), flush=True)
