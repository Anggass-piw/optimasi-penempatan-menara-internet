"""Maximum Coverage Location Problem (MCLP) penempatan menara BTS dengan PuLP."""
from pathlib import Path
import numpy as np
import pandas as pd
import pulp
from propagation_loss import coverage_radius_km, haversine_km

ROOT = Path(__file__).resolve().parents[1]


def load_villages(path=ROOT / "data/village_coords.csv"):
    return pd.read_csv(path)


def coverage_matrix(df, radius_km):
    lat = df["lat"].to_numpy(); lon = df["lon"].to_numpy()
    n = len(df)
    D = np.zeros((n, n))
    for i in range(n):
        D[i] = haversine_km(lat[i], lon[i], lat, lon)
    return D <= radius_km


def solve_mclp(k_towers=6, radius_km=None, df=None):
    df = load_villages() if df is None else df
    radius_km = coverage_radius_km() if radius_km is None else radius_km
    cover = coverage_matrix(df, radius_km)
    n = len(df)
    prob = pulp.LpProblem("mclp_bts", pulp.LpMaximize)
    x = [pulp.LpVariable(f"x_{j}", cat="Binary") for j in range(n)]
    y = [pulp.LpVariable(f"y_{i}", cat="Binary") for i in range(n)]
    prob += pulp.lpSum(df.loc[i, "population"] * y[i] for i in range(n))
    for i in range(n):
        coverers = [j for j in range(n) if cover[i, j]]
        prob += y[i] <= pulp.lpSum(x[j] for j in coverers)
    prob += pulp.lpSum(x) <= k_towers
    prob += pulp.lpSum(x) >= 1
    prob.solve(pulp.PULP_CBC_CMD(msg=False))
    chosen = [j for j in range(n) if pulp.value(x[j]) > 0.5]
    covered = [i for i in range(n) if pulp.value(y[i]) > 0.5]
    result = df.copy()
    result["tercakup"] = result.index.isin(covered).astype(int)
    result["menara"] = result.index.isin(chosen).astype(int)
    summary = {"status": pulp.LpStatus[prob.status], "k_towers": k_towers, "radius_km": round(radius_km, 2),
               "n_villages": n, "n_covered": len(covered),
               "pop_total": int(df["population"].sum()),
               "pop_covered": int(df.loc[covered, "population"].sum()),
               "coverage_pct": round(df.loc[covered, "population"].sum() / df["population"].sum() * 100, 2),
               "towers": [{"village_id": df.loc[j, "village_id"], "name": df.loc[j, "name"], "lat": float(df.loc[j, "lat"]),
                           "lon": float(df.loc[j, "lon"])} for j in chosen]}
    return summary, result, cover


if __name__ == "__main__":
    s, res, _ = solve_mclp()
    print("status:", s["status"], "| cakupan populasi:", s["coverage_pct"], "% dari", s["n_villages"], "desa")
    print("menara:", [(t["village_id"], t["name"]) for t in s["towers"]])
