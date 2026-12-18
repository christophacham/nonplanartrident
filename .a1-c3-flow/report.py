"""Figures and CSV for the A1 mini C3 study. usage: report.py OUTDIR CASE...
Maps: speed 0.55 mm above the print (arrows = in-plane direction), and vertical
sections through the nozzle (X=0 front-rear, Y=0 left-right).
"""
import sys, json, csv
from pathlib import Path
import numpy as np, matplotlib
matplotlib.use('Agg'); import matplotlib.pyplot as plt
from scipy.interpolate import RegularGridInterpolator as RGI
here = Path(__file__).resolve().parent
out = Path(sys.argv[1]); out.mkdir(parents=True, exist_ok=True)
cases = sys.argv[2:]
M = [json.loads((here / 'run' / c / 'metrics.json').read_text()) for c in cases]
mid = lambda a: .5 * (a[1:] + a[:-1])

def load(c):
    d = np.load(here / 'run' / c / 'post.npz'); return d
vmax = 6.0
n = len(cases)
fig, axs = plt.subplots(3, n, figsize=(5.2 * n, 14), squeeze=False)
for j, (c, m) in enumerate(zip(cases, M)):
    d = load(c); x, y, z, U, fl = d['x'], d['y'], d['z'], d['Ug'], d['fluid']
    xc, yc, zc = mid(x), mid(y), mid(z)
    ui = RGI((xc, yc, zc), U, bounds_error=False, fill_value=0)
    h = 0.55 - 0.2
    gx = np.linspace(-14, 14, 281); gy = np.linspace(-14, 14, 281)
    GX, GY = np.meshgrid(gx, gy, indexing='ij')
    V = ui(np.c_[GX.ravel(), GY.ravel(), np.full(GX.size, h)]).reshape(GX.shape + (3,))
    S = np.linalg.norm(V, axis=-1)
    ax = axs[0, j]
    im = ax.pcolormesh(gx, gy, S.T, cmap='viridis', vmin=0, vmax=vmax, shading='auto')
    sk = slice(None, None, 14)
    ax.quiver(GX[sk, sk], GY[sk, sk], V[sk, sk, 0], V[sk, sk, 1], color='w', scale=60, width=.004)
    for r in (2, 4, 8): ax.add_patch(plt.Circle((0, 0), r, fill=False, ec='w', lw=.6, ls='--'))
    ax.plot(*m['bed_peak_xy'], 'r+', ms=12, mew=2)
    ax.set_aspect('equal'); ax.set_title(f"{m['variant']} {m['duty']:.0f}%  {m['res']}\n0.55 mm above print  ring 2-4 mm {m['ring2_4_mean']:.2f} m/s", fontsize=9)
    ax.set_xlabel('X mm (+ right)'); ax.set_ylabel('Y mm (- front)')
    for row, (axis, lab) in enumerate([(0, 'X=0 section, Y front(-)/rear(+)'), (1, 'Y=0 section, X left(-)/right(+)')], start=1):
        ax = axs[row, j]
        i = np.searchsorted([x, y][axis], 0) - 1
        Ssec = np.linalg.norm(U.take(i, axis=axis), axis=-1); fsec = fl.take(i, axis=axis)
        Sm = np.ma.array(Ssec, mask=~fsec)
        o = [y, x][axis]
        ax.pcolormesh(o, z, Sm.T, cmap='viridis', vmin=0, vmax=vmax * 2, shading='flat')
        ax.pcolormesh(o, z, np.ma.array(np.ones_like(Ssec), mask=fsec).T, cmap='Greys', vmin=0, vmax=2, shading='flat')
        ax.set_xlim(-40, 32); ax.set_ylim(-0.3, 38); ax.set_aspect('equal'); ax.set_title(lab + f' (color 0-{vmax*2:.0f} m/s)', fontsize=9)
fig.colorbar(im, ax=axs[0, :].tolist(), shrink=.8, label='speed m/s (top row)')
plt.savefig(out / 'C3 airflow maps.png', dpi=110, bbox_inches='tight')

names = ['front', 'front-right', 'right', 'rear-right', 'rear', 'rear-left', 'left', 'front-left']
with open(out / 'Airflow.csv', 'w', newline='') as f:
    w = csv.writer(f)
    w.writerow(['case', 'variant', 'fan_duty_pct', 'mesh', 'fluid_cells', 'iteration', 'fan_flow_L_min', 'corner_spill_L_min', 'fan_static_Pa', 'flow_change_last_100_it_pct',
                'avg_iterations', 'ring_2_4mm_mean_speed_m_s', 'ring_2_4mm_min_m_s', 'ring_2_4mm_max_m_s', 'ring_4_8mm_mean_speed_m_s'] + [f'speed_{s}_m_s' for s in names] +
               ['ring_2_4mm_speed_of_mean_velocity_m_s'] + [f'mean_velocity_{s}_m_s' for s in names] + ['bed_peak_Pa', 'bed_peak_x_mm', 'bed_peak_y_mm'])
    for m in M:
        w.writerow([m['case'], m['variant'], m['duty'], m['res'], m['cells'], m['iteration'], round(m['inlet_Lmin'], 2), round(m['corner_spill_Lmin'], 2), round(m['inlet_static_Pa'], 1),
                    round(m['inlet_change_last100_pct'], 3), '%d-%d' % tuple(m['probe_iterations']), round(m['probe_ring2_4_mean'], 3), round(m['probe_ring2_4_min'], 3),
                    round(m['probe_ring2_4_max'], 3), round(m['probe_ring4_8_mean'], 3)] + [round(m['probe_sectors'][s], 3) for s in names] +
                   [round(m['ring2_4_mean'], 3)] + [round(m['sectors'][s], 3) for s in names] + [round(m['bed_peak_Pa'], 1)] + [round(v, 1) for v in m['bed_peak_xy']])
print('written', out)

# probe history: ring 2-4 mm mean speed against iteration for every case
fig, ax = plt.subplots(figsize=(9, 4))
for c, m in zip(cases, M):
    pz = here / 'run' / c / 'probes.npz'
    if not pz.exists(): continue
    h = np.load(pz)
    ax.plot(h['it'], h['r24'], lw=.8, label=f"{m['variant']} {m['duty']:.0f}% {m['res']}")
ax.set_xlabel('iteration'); ax.set_ylabel('ring 2-4 mm mean speed, m/s'); ax.grid(lw=.3); ax.legend(fontsize=8)
ax.set_title('Jet swing near the nozzle (0.55 mm above the print). Averages use iterations after 200 (80% cases) or after 100 (100% cases, restarted from 80%).', fontsize=8)
plt.savefig(out / 'C3 ring speed history.png', dpi=110, bbox_inches='tight')
