"""
Coordinated Matplotlib plotting style for the AOSF Standard Paper Format.
Matches aosf.sty palette: Deep Teal-Slate (#184E59) + Warm Terracotta (#B8522E).
"""
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

TEAL = "#184E59"
TERRA = "#B8522E"
STONE_FILL = "#E8ECEF"
STONE_EDGE = "#8A99A4"


def apply_aosf_style() -> None:
    """Apply the official AOSF publication typography and color defaults."""
    plt.rcParams.update({
        "font.family": "DejaVu Sans",
        "font.size": 8.4,
        "axes.spines.top": False,
        "axes.spines.right": False,
        "axes.edgecolor": "#334155",
        "axes.linewidth": 0.75,
        "xtick.color": "#334155",
        "ytick.color": "#334155",
        "text.color": "#0F172A",
        "axes.grid": True,
        "grid.color": "#E2E8F0",
        "grid.linestyle": "--",
        "grid.linewidth": 0.45,
    })


def generate_demo_figures(out_dir: str | Path | None = None) -> None:
    """Generate the starter full-width and single-column vector PDF figures."""
    target_dir = (
        Path(out_dir)
        if out_dir is not None
        else Path(__file__).resolve().parent.parent / "figures"
    )
    target_dir.mkdir(parents=True, exist_ok=True)
    apply_aosf_style()
    rng = np.random.default_rng(108)

    # Full-width figure (6.8 in matches two-column \textwidth)
    fig, ax = plt.subplots(figsize=(6.8, 2.85), dpi=300)
    horizons = np.arange(1, 17)
    box_data, high_x, high_y, mean_ctrl, mean_treat = [], [], [], [], []
    for h in horizons:
        base = 2.6 + 0.9 * np.sin(h / 4.8) - 0.04 * h
        ctrl = rng.normal(base, 0.52, size=45)
        box_data.append(ctrl)
        mean_ctrl.append(np.median(ctrl))
        treat = rng.normal(base + 0.85 - 0.025 * h, 0.45, size=5)
        for y in treat:
            high_x.append(h + rng.uniform(-0.14, 0.14))
            high_y.append(y)
        mean_treat.append(np.mean(treat))

    ax.boxplot(
        box_data, positions=horizons, widths=0.50, patch_artist=True, showfliers=False,
        boxprops=dict(facecolor=STONE_FILL, edgecolor=STONE_EDGE, linewidth=0.7),
        medianprops=dict(color="#475569", linewidth=0.9),
        whiskerprops=dict(color=STONE_EDGE, linewidth=0.7),
        capprops=dict(color=STONE_EDGE, linewidth=0.7), zorder=1,
    )
    ax.scatter(
        high_x, high_y, color=TEAL, s=11, alpha=0.78, zorder=3,
        label="Constrained cities (realizations)",
    )
    x_s = np.linspace(1, 16, 120)
    ax.plot(
        x_s, np.poly1d(np.polyfit(horizons, mean_treat, 3))(x_s),
        color=TEAL, lw=1.7, zorder=4, label="Supply-constrained trend (LOWESS)",
    )
    ax.plot(
        x_s, np.poly1d(np.polyfit(horizons, mean_ctrl, 3))(x_s),
        color=TERRA, lw=1.6, zorder=4, label="Elastic-supply benchmark (LOWESS)",
    )
    ax.set_xlabel("Quarters since local productivity shock ($h$)", fontsize=8.8, fontweight="bold")
    ax.set_ylabel("Cumulative rent growth (%)", fontsize=8.8, fontweight="bold")
    ax.set_xticks(horizons)
    ax.set_xticklabels([f"Q{h}" for h in horizons], fontsize=7.5)
    ax.set_ylim(0.5, 5.8)
    ax.legend(frameon=False, fontsize=7.6, loc="upper right")
    plt.tight_layout()
    fig.savefig(target_dir / "fig_bespoke_wide.pdf", bbox_inches="tight")
    plt.close(fig)

    # Single-column figure (3.3 in matches \columnwidth)
    fig, ax = plt.subplots(figsize=(3.3, 2.45), dpi=300)
    eps = np.linspace(0.5, 4.0, 26)
    pt = 0.76 * np.exp(-0.40 * eps) + 0.14 + rng.normal(0, 0.03, size=eps.size)
    x_l = np.linspace(0.45, 4.05, 80)
    y_l = 0.76 * np.exp(-0.40 * x_l) + 0.14
    ax.fill_between(x_l, y_l - 0.06, y_l + 0.06, color=TEAL, alpha=0.13)
    ax.plot(x_l, y_l, color=TEAL, lw=1.6, label="Fitted pass-through")
    ax.scatter(eps, pt, color=TERRA, s=15, alpha=0.88, zorder=3, label="City observations")
    ax.set_xlabel(r"Housing supply elasticity ($\varepsilon_i$)", fontsize=8.4, fontweight="bold")
    ax.set_ylabel("Rent pass-through elasticity", fontsize=8.4, fontweight="bold")
    ax.set_xlim(0.4, 4.1)
    ax.set_ylim(0.15, 0.85)
    ax.legend(frameon=False, fontsize=7.4, loc="upper right")
    plt.tight_layout()
    fig.savefig(target_dir / "fig_bespoke_col.pdf", bbox_inches="tight")
    plt.close(fig)


if __name__ == "__main__":
    generate_demo_figures()
