import csv
import os
from datetime import datetime, timezone

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
csv_path = os.path.join(BASE, "data", "indonesia-rice-affordability-index-38prov-2026.csv")
out_path = os.path.join(BASE, "docs", "early-warning-bulletin-latest.md")

with open(csv_path, encoding="utf-8") as f:
    rows = list(csv.DictReader(f))

critical = [r for r in rows if r["structural_risk_tier"] == "Critical"]
high = [r for r in rows if r["structural_risk_tier"] == "High"]
top_squeeze = sorted(rows, key=lambda r: float(r["rice_affordability_ratio_pct"]), reverse=True)[:5]

lines = [
    "# PEOPLE FIRST AI — Automated Early Warning Bulletin",
    "",
    f"**Generated:** {datetime.now(timezone.utc).strftime('%Y-%m-%d %H:%M UTC')}  ",
    f"**Coverage:** {len(rows)} Provinces | **Critical Tier:** {len(critical)} | **High-Squeeze Tier:** {len(high)}",
    "",
    "## Top 5 Most Squeezed Provinces (4-Person Household Rice Affordability Ratio vs. UMP 2026)",
    "",
    "| Province | Zone | UMP 2026 (Rp) | Benchmark Rice (Rp/kg) | 4P Affordability Ratio | UMP Capacity (kg/mo) |",
    "|---|---|---:|---:|---:|---:|",
]
for r in top_squeeze:
    lines.append(
        f"| {r['province']} | {r['bapanas_het_zone']} | {int(r['ump_2026_idr']):,} | "
        f"{int(r['benchmark_price_idr_kg']):,} | {r['rice_affordability_ratio_pct']}% | {r['ump_rice_purchasing_capacity_kg_mo']} |"
    )

with open(out_path, "w", encoding="utf-8") as f:
    f.write("\n".join(lines) + "\n")
print("Generated:", out_path)
