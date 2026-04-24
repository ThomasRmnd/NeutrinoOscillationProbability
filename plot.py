import matplotlib as mpl
import matplotlib.pyplot as plt
from matplotlib.ticker import AutoMinorLocator
import numpy as np

from parameters import oscillation_parameters__pdg_2025__NMO, oscillation_parameters__pdg_2025__IMO
from probability import neutrino_oscillation_probability

def set_latex_style():
    mpl.rcParams.update({
        "text.usetex": True, 
        "font.family": "serif", 
        "font.serif": ["Computer Modern Serif"], 
        "mathtext.fontset": "cm", 

        "font.size": 22, 
        "axes.labelsize": 22, 
        "axes.titlesize": 22, 
        "xtick.labelsize": 18, 
        "ytick.labelsize": 18, 
        "legend.fontsize": 18, 

        "axes.linewidth": 1.35, 
        "xtick.direction": "in", 
        "ytick.direction": "in", 
        "xtick.major.size": 10,
        "ytick.major.size": 10,
        "xtick.minor.size": 5,
        "ytick.minor.size": 5,
        "xtick.major.width": 1.25,
        "ytick.major.width": 1.25,
        "xtick.minor.width": 0.75,
        "ytick.minor.width": 0.75,
        "xtick.top": True,
        "ytick.right": True,

        "legend.frameon": False,

        "figure.figsize": (8, 6),
        "figure.dpi": 120,

        "savefig.bbox": "tight",
        "savefig.dpi": 300,

    })

set_latex_style()

osc_params_nmo = oscillation_parameters__pdg_2025__NMO
osc_params_imo = oscillation_parameters__pdg_2025__IMO

x = np.logspace(-1.097, 2.0, 100000) # km/MeV
L = 52.5 # km
E = np.linspace(1.8, 10.0, 100000)
x_juno = L / E # km/MeV

prob_nmo = neutrino_oscillation_probability(x, osc_params_nmo)
prob_imo = neutrino_oscillation_probability(x, osc_params_imo)

prob_nmo_juno = neutrino_oscillation_probability(x_juno, osc_params_nmo)
prob_imo_juno = neutrino_oscillation_probability(x_juno, osc_params_imo)

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 6), sharey=True, gridspec_kw={"wspace": 0.05})

ax1.plot(x, prob_nmo, color="#648fff", lw=1.75, label="NMO", zorder=3)
ax1.plot(x, prob_imo, color="#ff6464", lw=1.75, label="IMO", zorder=3)

ax2.plot(E, prob_nmo_juno, color="#648fff", lw=1.75, zorder=3)
ax2.plot(E, prob_imo_juno, color="#ff6464", lw=1.75, zorder=3)

arrow_right = dict(arrowstyle="->", color="black", lw=1.0, mutation_scale=8)
arrow_double = dict(arrowstyle="<->", color="black", lw=1.0, mutation_scale=8)

# Arrow 1: \Delta m_{31}^2 / \theta_{13}

x1 = np.pi / (2.0 * 1267.0 * osc_params_nmo["delta_m31_sq"])
y1 = neutrino_oscillation_probability(x1, osc_params_nmo)

ax1.annotate("", xy=(x1, y1 - 0.005), xytext=(np.min(x), y1 - 0.005), arrowprops=arrow_right, annotation_clip=False)
ax1.text(np.sqrt(np.min(x) * x1), y1 - 0.05, r"$\Delta m^2_{31}$", ha="center", va="center", color="black", clip_on=False)

ax1.annotate("", xy=(x1, y1 - 0.005), xytext=(x1, 1.0 + 0.005), arrowprops=arrow_double, annotation_clip=False)
ax1.text(x1 + 0.15, 0.885, r"$\theta_{13}$", ha="center", va="center", color="black")

ax2.annotate("", xy=(6.93, 0.567), xytext=(7.98, 0.567), arrowprops=arrow_double, annotation_clip=False)
ax2.text((7.98 + 6.93) / 2.0, 0.567 - 0.05, r"$\Delta m^2_{31}$", ha="center", va="center", color="black", clip_on=False)

ax2.annotate("", xy=(7.98, 0.567), xytext=(7.98, 0.679), arrowprops=arrow_double, annotation_clip=False)
ax2.text(7.98 + 0.4, (0.567 + 0.679) / 2.0, r"$\theta_{13}$", ha="center", va="center", color="black")

# Arrow 2: \Delta m_{21}^2 / \theta_{12}

x2 = np.pi / (2.0 * 1267.0 * osc_params_nmo["delta_m21_sq"])
y2 = neutrino_oscillation_probability(x2, osc_params_nmo)

ax1.annotate("", xy=(x2, y2 - 0.005), xytext=(np.min(x), y2 - 0.005), arrowprops=arrow_right, annotation_clip=False)
ax1.text(np.sqrt(np.min(x) * x2), y2 - 0.05, r"$\Delta m^2_{21}$", ha="center", va="center", color="black", clip_on=False)

ax1.annotate("", xy=(x2, y2 + 0.01), xytext=(x2, 1.0 + 0.005), arrowprops=arrow_double, annotation_clip=False)
ax1.text(x2 - 4.0, (y2 + 0.01 + 1.0) / 2.0, r"$\theta_{12}$", ha="center", va="center", color="black")

ax2.annotate("", xy=(3.15, y2 - 0.005), xytext=(np.min(E), y2 - 0.005), arrowprops=arrow_right, annotation_clip=False)
ax2.text((np.min(E) + 3.15) / 2.0, y2 - 0.05, r"$\Delta m^2_{21}$", ha="center", va="center", color="black", clip_on=False)

ax2.annotate("", xy=(3.20, y2 + 0.01), xytext=(3.20, 1.0 + 0.005), arrowprops=arrow_double, annotation_clip=False)
ax2.text(3.20 - 0.3, (y2 + 0.01 + 1.0) / 2.0, r"$\theta_{12}$", ha="center", va="center", color="black")

# Axes & labels

ax1.set_xlabel(r'$L/E_{\bar{\nu}_e}$ (km/MeV)')
ax1.set_ylabel(r'$P(\bar{\nu}_e \to \bar{\nu}_e)$')
ax1.set_xlim(np.min(x), np.max(x))
ax1.set_ylim(0, 1.05)
ax1.set_xscale("log")
legend = ax1.legend(framealpha=0.0, loc="center", bbox_to_anchor=(0.15, 0.475))
ax1.grid(which="major", color='#2a2a3a', lw=0.5, linestyle="--", alpha=0.7)

ax2.set_xlabel(r'$52.5/E_{\bar{\nu}_e}$ (km/MeV)')
ax2.set_xlim(np.min(E), np.max(E))
ax2.xaxis.set_minor_locator(AutoMinorLocator(5))
ax2.yaxis.set_minor_locator(AutoMinorLocator(5))
ax2.grid(which="major", color='#2a2a3a', lw=0.5, linestyle="--", alpha=0.7)

fig.subplots_adjust(left=0.06, right=0.98, bottom=0.12, top=0.95, wspace=0.05)
plt.show()