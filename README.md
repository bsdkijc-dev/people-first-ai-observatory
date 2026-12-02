# PEOPLE FIRST AI — Indonesia Food Poverty & Economic Justice Observatory

[![Verify Observatory Data & Integrity](https://github.com/bsdkijc-dev/people-first-ai-observatory/actions/workflows/verify-observatory.yml/badge.svg)](https://github.com/bsdkijc-dev/people-first-ai-observatory/actions/workflows/verify-observatory.yml)

**Live Dashboard:** https://bsdkijc-dev.github.io/people-first-ai-observatory/  
**Kaggle Dataset:** https://www.kaggle.com/datasets/judicialcollege/indonesia-rice-affordability-2026

An evidence-driven, zero-imputation public-interest intelligence observatory monitoring rice affordability, living-wage fairness, supply-chain price wedges, and social-protection exclusion gaps across all **38 Indonesian provinces** (2026–2045).

## Repository Contents
- `index.html` — Interactive 4-tab Observatory with Household Rice Squeeze Calculator, 38-Province Index + CSV Export, Supply-Chain Price Wedge, and 2027 Fiscal Simulator.
- `data/indonesia-rice-affordability-index-38prov-2026.csv` — All 38 provinces (BPS Mar 2026 poverty, Kemnaker UMP 2026, Bapanas HET Zones 1–3, Affordability Ratio, and UMP Rice Capacity).
- `data/supply-chain-markup-and-wage-divergence-2026.csv` — Farmgate GKP HPP to retail and interior Papua price ladder + YoY price-wage divergence.
- `data/social-protection-exclusion-audit-2026.csv` — Program Sembako/BPNT, PKH, informal workforce (Sakernas Aug 2026), and BULOG CBP/SPHP coverage audit.
- `data/intervention-fiscal-costing-2027.csv` — Transparent RAPBN 2027 fiscal costing for BPNT indexation, PKH Q4 buffer, and eastern freight subsidies.
- `data/source-provenance-registry-2026.csv` — Authoritative source registry with publication dates, geographic coverage, and confidence levels.
- `docs/people-first-policy-brief-roadmap.md` — Five-Level Economic Justice Policy Brief & 2027–2045 Roadmap.
- `docs/data-dictionary-and-methodology.md` — Formulas, zero-imputation rules, and dignity/privacy safeguards.
- `tests/test_observatory.py` — Automated verification suite for all datasets and fiscal arithmetic.

## Local Verification
```bash
python3 -m unittest discover -s tests -p "test_*.py" -v
```
