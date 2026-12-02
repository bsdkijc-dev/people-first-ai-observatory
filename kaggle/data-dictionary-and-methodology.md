# Data Dictionary, Analytical Formulas & Governance Safeguards

## 1. Core Analytical Formulas (PEOPLE FIRST AI Section 5)
- **Rice Affordability Ratio (%):** `(Monthly Household Rice Spend / Monthly Household Income) * 100`, benchmarked for a 4-person household consuming `33.2 kg/month` (`8.3 kg/capita/month`, grounded in Susenas/Kementan household consumption range `96.5–100.75 kg/capita/year`).
- **Rice Purchasing Capacity (kg/month):** `Disposable Monthly Income (or UMP 2026) / Local Benchmark Rice Price (Rp/kg)`.
- **Engel Food Burden (%):** `(Total Monthly Food Spend / Total Household Income) * 100`.
- **Price-Income Divergence Gap (pp):** `Annual Rice Price Inflation (%) - Annual Nominal Wage Growth (%)` (`4.83% - 2.70% = +2.13 pp` price lead, i.e. `-2.13 pp` real staple-wage erosion in 2026).

## 2. Data Hygiene & Zero-Imputation Policy
- All CSV files are UTF-8 encoded with pure numeric values (no `Rp` prefixes or thousand-separator dots/commas).
- Unobserved provincial retail rice prices remain blank (`""`) in `observed_rice_price_idr_kg`, while `benchmark_price_idr_kg` transparently applies the BPS November 2026 national retail average (`15706`) where provincial retail observations are absent.

## 3. Dignity, Privacy & Ethical Safeguards (Section 9)
- Zero individual household records, NIK, KK, bank accounts, or addresses are collected or published.
- Analytical risk tiers (`Critical`, `High`, `Moderate`) are policy-research indicators and never determine or revoke statutory Kemensos DTSEN eligibility.
