"""Peta cakupan menara BTS dan desa yang terlayani."""
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Circle
from mclp_bts import solve_mclp

ROOT = Path(__file__).resolve().parents[1]


def make_map(k_towers=6, out=ROOT / "peta_coverage_bts.png"):
    s, res, _ = solve_mclp(k_towers=k_towers)
    fig, ax = plt.subplots(figsize=(10, 8))
    unc = res[res.tercakup == 0]; cov = res[(res.tercakup == 1) & (res.menara == 0)]; towers = res[res.menara == 1]
    ax.scatter(unc["lon"], unc["lat"], s=unc["population"] / 120, color="#9e9e9e", edgecolor="black", alpha=0.6, label=f"belum tercakup ({len(unc)})")
    ax.scatter(cov["lon"], cov["lat"], s=cov["population"] / 120, color="#66bb6a", edgecolor="black", alpha=0.8, label=f"tercakup ({len(cov)})")
    for _, t in towers.iterrows():
        ax.scatter(t["lon"], t["lat"], marker="^", s=260, color="#c62828", edgecolor="black", zorder=5)
        ax.add_patch(Circle((t["lon"], t["lat"]), s["radius_km"] / 111.0, fill=True, color="#ef5350", alpha=0.08, ec="#c62828", ls="--", lw=1))
        ax.annotate(t["name"], (t["lon"], t["lat"]), xytext=(5, 6), textcoords="offset points", fontsize=8, fontweight="bold", color="#b71c1c")
    ax.set_xlabel("Longitude"); ax.set_ylabel("Latitude")
    ax.set_title(f"Penempatan {k_towers} Menara BTS (MCLP) - cakupan {s['coverage_pct']}% populasi, radius {s['radius_km']} km")
    ax.legend(loc="lower left", fontsize=8); ax.grid(alpha=0.3)
    fig.tight_layout(); fig.savefig(out, dpi=120); plt.close(fig)
    return s, out


if __name__ == "__main__":
    s, out = make_map()
    print("cakupan populasi:", s["coverage_pct"], "% | desa tercakup:", s["n_covered"], "/", s["n_villages"])
    print("menara terpilih:", [(t["village_id"], t["name"]) for t in s["towers"]])
    print("peta:", out)
