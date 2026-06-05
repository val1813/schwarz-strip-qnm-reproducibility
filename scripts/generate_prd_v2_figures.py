"""
PRD figure-generation script. Data are read from data/prd_v2_data.json.
External numerical inputs are recorded there: Berti/Leaver QNM values,
Kerr geometric quantities, and Slepian concentration data.

Figure specs:
  - Single column: 88 mm (3.46 in), Double column: 180 mm (7.09 in)
  - Min 600 dpi for line art
  - Sans-serif font (Helvetica/Arial), min 5-7 pt after scaling
  - Panel labels: bold lowercase a, b, c
  - Colorblind-friendly palette
"""
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, FancyArrowPatch
import json
from pathlib import Path

# Compact journal style
plt.rcParams.update({
    'font.size': 7,
    'font.family': 'sans-serif',
    'font.sans-serif': ['Arial', 'Helvetica', 'DejaVu Sans'],
    'mathtext.fontset': 'dejavusans',
    'figure.dpi': 600,
    'savefig.dpi': 600,
    'savefig.bbox': 'tight',
    'savefig.pad_inches': 0.02,
    'axes.linewidth': 0.5,
    'axes.labelsize': 7,
    'axes.titlesize': 8,
    'xtick.labelsize': 6,
    'ytick.labelsize': 6,
    'xtick.major.width': 0.4,
    'ytick.major.width': 0.4,
    'xtick.major.size': 2.5,
    'ytick.major.size': 2.5,
    'lines.linewidth': 0.9,
    'lines.markersize': 3.5,
    'legend.fontsize': 6,
    'legend.frameon': True,
    'legend.framealpha': 0.9,
    'legend.edgecolor': '0.8',
})

# Colorblind-friendly palette (Okabe-Ito)
CB_BLUE = '#0072B2'
CB_ORANGE = '#E69F00'
CB_GREEN = '#009E73'
CB_RED = '#D55E00'
CB_PURPLE = '#CC79A7'
CB_CYAN = '#56B4E9'
CB_GREY = '#999999'

# Sizes in inches
SINGLE_COL = 3.46   # 88 mm
DOUBLE_COL = 7.09   # 180 mm

# Load verified data
ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / 'data' / 'prd_v2_data.json'
FIGURES = ROOT / 'figures'
FIGURES.mkdir(exist_ok=True)

with DATA.open('r', encoding='utf-8') as f:
    data = json.load(f)

def panel_label(ax, label, x=-0.12, y=1.08):
    ax.text(x, y, label, transform=ax.transAxes, fontsize=9,
            fontweight='bold', va='top', ha='right')

# ============================================================
# Fig 1: Schwarz Strip (conceptual diagram)
# Double column width
# ============================================================
fig1, ax1 = plt.subplots(figsize=(DOUBLE_COL, 2.6))

W = np.pi  # strip width (kappa=1)

# Strip background
strip = Rectangle((-5, 0), 10, W, fc='#E8F0FE', ec='none', zorder=0)
ax1.add_patch(strip)

# Boundaries
ax1.axhline(0, color='k', lw=1.2, zorder=2)
ax1.axhline(W, color='k', lw=1.2, ls='--', zorder=2)

# Boundary labels
ax1.text(0, -0.35, r'Real axis: observables $\in\mathbb{R}$ (Theorem 1)',
         ha='center', fontsize=6.5, color='#333')
ax1.text(0, W+0.3, r'CPT conjugate boundary: $\mathrm{Im}(z) = \pi/\kappa$',
         ha='center', fontsize=6.5, color='#333')

# V+ and V- sectors
ax1.text(-2.5, W*0.25, r'$V_+$ (positive frequency)', fontsize=7,
         color=CB_BLUE, ha='center', style='italic')
ax1.text(-2.5, W*0.7, r'$V_- = V_+^*$ (Schwarz-locked)', fontsize=7,
         color=CB_RED, ha='center', style='italic')

# Dividing line
ax1.axhline(W/2, color='#bbb', lw=0.5, ls=':', zorder=1)

# Width annotation
ax1.annotate('', xy=(4.0, W-0.08), xytext=(4.0, 0.08),
             arrowprops=dict(arrowstyle='<->', color='#444', lw=0.7))
ax1.text(4.3, W/2, r'$W = \pi/\kappa$', fontsize=7.5, va='center', color='#444')

# Decay arrow
ax1.annotate('', xy=(-4.0, 0.15), xytext=(-4.0, W*0.55),
             arrowprops=dict(arrowstyle='->', color=CB_BLUE, lw=1.0))
ax1.text(-4.6, W*0.32, r'$e^{-\omega y}$', fontsize=7, color=CB_BLUE,
         ha='center', va='center')

# Theorem boxes
bbox_style = dict(fc='white', ec='#888', lw=0.3, pad=1.5, boxstyle='round,pad=0.3')
ax1.text(2.2, W*0.13, 'Thm 4: positive-frequency $J$', fontsize=5.5,
         color=CB_BLUE, ha='center', bbox={**bbox_style, 'ec': CB_BLUE})
ax1.text(2.2, W*0.42, 'Thm 5: normal probabilities', fontsize=5.5,
         color=CB_GREEN, ha='center', bbox={**bbox_style, 'ec': CB_GREEN})
ax1.text(2.2, W*0.65, 'Thm 6: analytic uniqueness', fontsize=5.5,
         color=CB_RED, ha='center', bbox={**bbox_style, 'ec': CB_RED})
ax1.text(2.2, W*0.87, 'Thm 7: recovery hardness', fontsize=5.5,
         color=CB_PURPLE, ha='center', bbox={**bbox_style, 'ec': CB_PURPLE})

ax1.set_xlim(-5.2, 5.2)
ax1.set_ylim(-0.6, W+0.55)
ax1.set_xlabel(r'Re$(z) = t$')
ax1.set_ylabel(r'Im$(z)$')
ax1.set_title(r'The Schwarz strip $S = \{0 < \mathrm{Im}(z) < \pi/\kappa\}$', fontsize=8)

plt.tight_layout()
fig1.savefig(FIGURES / 'fig1_strip.pdf')
fig1.savefig(FIGURES / 'fig1_strip.png')
plt.close(fig1)

# ============================================================
# Fig 2: Schwarzschild QNM comparison
# Double column: left = |Im(w)| vs n, right = % error
# ============================================================
d2 = data['fig2']
n_arr = np.array(d2['n'])
leaver = np.array(d2['leaver'])
pred = np.array(d2['keff_pred'])
asymp = np.array(d2['asymptotic'])
params = d2['params']

fig2, (ax2a, ax2b) = plt.subplots(1, 2, figsize=(DOUBLE_COL, 2.6),
                                   gridspec_kw={'width_ratios': [1.3, 1]})

# Panel a: absolute values
ax2a.plot(n_arr, leaver, 'o', color='k', ms=4.5, zorder=5, label='Leaver (exact)',
          markerfacecolor='k', markeredgewidth=0.3)
ax2a.plot(n_arr, pred, 's', color=CB_BLUE, ms=3.5, zorder=4,
          markerfacecolor=CB_BLUE, markeredgecolor=CB_BLUE,
          label=r'$\kappa_{\mathrm{eff}}$ prediction')

nc = np.linspace(0, 7.5, 100)
ax2a.plot(nc, (nc+0.5)*params['kappa'], '--', color=CB_GREY, lw=0.6,
          label=r'$(n+\frac{1}{2})\kappa$')
ax2a.plot(nc, (nc+0.5)*params['Lambda'], ':', color=CB_RED, lw=0.6,
          label=r'$(n+\frac{1}{2})\Lambda$')

ax2a.set_xlabel('Overtone number $n$')
ax2a.set_ylabel(r'$|\mathrm{Im}(\omega_n)|\;[M^{-1}]$')
ax2a.legend(fontsize=5.5, loc='upper left', framealpha=0.95)
ax2a.set_xlim(-0.3, 7.5)
ax2a.set_ylim(0, 1.9)
panel_label(ax2a, 'a')

# Panel b: prediction error (n>=1)
errors = 100*(pred - leaver)/leaver
colors_list = [CB_GREY] + [CB_BLUE if e >= 0 else CB_RED for e in errors[1:]]
edge_list = ['#666'] + [CB_BLUE if e >= 0 else CB_RED for e in errors[1:]]
ax2b.bar(n_arr, errors, color=colors_list, alpha=0.85, width=0.55,
         edgecolor=edge_list, linewidth=0.3)

ax2b.axhline(0, color='k', lw=0.3)
ax2b.axhspan(-4, 4, color='#E8F5E9', alpha=0.5, zorder=0)
ax2b.text(7.2, 3.3, r'$\pm4\%$', fontsize=5.5, color=CB_GREEN, ha='right')
ax2b.annotate('calibration', xy=(0, errors[0]), xytext=(1.8, -5.5),
              fontsize=5, color=CB_GREY, ha='center',
              arrowprops=dict(arrowstyle='->', color=CB_GREY, lw=0.5))

ax2b.set_xlabel('Overtone number $n$')
ax2b.set_ylabel('Error (%)')
ax2b.set_xlim(-0.5, 7.5)
ax2b.set_ylim(-7, 7)
panel_label(ax2b, 'b')

fig2.suptitle(r'Schwarzschild $l=2$ QNM: $\kappa=0.25$, $\Lambda=0.178$, $n_*$ fixes the interpolation scale',
              fontsize=6.5, y=0.99)
plt.tight_layout(rect=[0, 0, 1, 0.96])
fig2.savefig(FIGURES / 'fig2_qnm.pdf')
fig2.savefig(FIGURES / 'fig2_qnm.png')
plt.close(fig2)

# ============================================================
# Fig 3: Slepian recovery hardness
# Double column
# ============================================================
d3 = data['fig3']
NSh = np.array(d3['N_Sh'])
oml = np.array(d3['one_minus_lambda0'])
cond = np.array(d3['condition_number'])

fig3, (ax3a, ax3b) = plt.subplots(1, 2, figsize=(DOUBLE_COL, 2.6))

# Panel a: 1 - lambda_0
ax3a.semilogy(NSh, oml, 'o-', color=CB_BLUE, ms=4, lw=0.8,
              markeredgewidth=0.3)

# Fit line
mask = np.array(oml) > 1e-15
fit = np.polyfit(NSh[mask], np.log(np.array(oml)[mask]), 1)
NSh_fit = np.linspace(2, 22, 100)
ax3a.semilogy(NSh_fit, np.exp(fit[1])*np.exp(fit[0]*NSh_fit), '--',
              color=CB_RED, lw=0.7,
              label=f'Fit: $\\exp({fit[0]:.2f}\\,N_{{\\mathrm{{Sh}}}})$')

ax3a.set_xlabel(r'Shannon number $N_{\mathrm{Sh}}$')
ax3a.set_ylabel(r'$1 - \lambda_0$')
ax3a.legend(fontsize=5.5)
ax3a.set_xlim(2, 22)
ax3a.grid(True, alpha=0.15, lw=0.3)
panel_label(ax3a, 'a')

# Panel b: condition number
ax3b.semilogy(NSh, cond, 's-', color=CB_RED, ms=4, lw=0.8,
              markeredgewidth=0.3)
ax3b.set_xlabel(r'Shannon number $N_{\mathrm{Sh}}$')
ax3b.set_ylabel(r'Condition number $\geq 1/(1-\lambda_0)$')
ax3b.set_xlim(2, 22)
ax3b.grid(True, alpha=0.15, lw=0.3)

# Physical scale annotation
ax3b.axvline(12.6, color=CB_GREEN, ls=':', alpha=0.7, lw=0.7)
ax3b.text(13.2, 1e8, r'$\sim S_{\mathrm{BH}}$', fontsize=5.5,
          color=CB_GREEN, va='center')
panel_label(ax3b, 'b')

fig3.suptitle('Analytic uniqueness (Thm 6), recovery ill-conditioned (Thm 7)',
              fontsize=7.5, y=0.99)
plt.tight_layout(rect=[0, 0, 1, 0.96])
fig3.savefig(FIGURES / 'fig3_slepian.pdf')
fig3.savefig(FIGURES / 'fig3_slepian.png')
plt.close(fig3)

# ============================================================
# Fig 4: Kerr prediction errors
# Single column
# ============================================================
d4 = data['fig4']
a_vals = list(d4.keys())
avg_err = [d4[a]['avg_err'] for a in a_vals]
max_err = [d4[a]['max_err'] for a in a_vals]

fig4, ax4 = plt.subplots(figsize=(SINGLE_COL, 2.4))

x = np.arange(len(a_vals))
w = 0.3

ax4.bar(x - w/2, avg_err, w, color=CB_BLUE, alpha=0.85,
        label='Avg |error|', edgecolor=CB_BLUE, lw=0.3)
ax4.bar(x + w/2, max_err, w, color=CB_ORANGE, alpha=0.85,
        label='Max |error|', edgecolor=CB_ORANGE, lw=0.3)

ax4.axhline(4, color=CB_GREY, lw=0.4, ls=':')
ax4.text(3.55, 4.2, '4%', fontsize=5, color=CB_GREY, ha='right')

ax4.set_xticks(x)
ax4.set_xticklabels([f'$a/M={a}$' for a in a_vals])
ax4.set_ylabel('Benchmark error (%)')
ax4.set_title(r'Kerr $l=2$, $m=2$: calibrated fundamental, overtone benchmark', fontsize=7)
ax4.legend(fontsize=5.5, loc='upper right')
ax4.set_ylim(0, 5)

# Schwarzschild annotation
ax4.annotate('RMS-optimal\nSchwarzschild', xy=(0, max_err[0]),
             xytext=(0.8, 4.4), fontsize=5, ha='center', color=CB_BLUE,
             arrowprops=dict(arrowstyle='->', color=CB_BLUE, lw=0.5))

plt.tight_layout()
fig4.savefig(FIGURES / 'fig4_kerr.pdf')
fig4.savefig(FIGURES / 'fig4_kerr.png')
plt.close(fig4)

print("4 figures generated (PRD package, 600 dpi):")
print("  fig1_strip.pdf/png    - Schwarz strip conceptual diagram")
print("  fig2_qnm.pdf/png      - Schwarzschild QNM comparison")
print("  fig3_slepian.pdf/png   - Slepian recovery hardness")
print("  fig4_kerr.pdf/png      - Kerr error summary")
