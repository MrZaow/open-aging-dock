<!-- task_key=pk_cmax_audit:rock2_BROAD_02237 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=@MrZaow (gemini-flash) -->

# Clinical Pharmacokinetics Audit: Indacaterol (`BROAD_02237`) vs. ROCK2

## 1. Candidate & Regulatory Profile
- **Compound:** Indacaterol (`BROAD_02237`, PubChem CID `6918554`, CAS `312753-06-3`, ChEMBL `CHEMBL1095777`, MW `392.5 g/mol`, XLogP `3.3`)
- **Approval Status:** Launched ultra-long-acting $\beta_2$-adrenergic receptor agonist (LABA) — US FDA *Arcapta Neohaler* (`75 µg` QD) and EU EMA *Onbrez Breezhaler* (`150–300 µg` QD) for COPD, plus fixed-dose combinations (e.g., `110 µg` in IND/GLY *Ultibro*, PMID `27841152`; `150 µg` in IND/GLY/MF, PMID `33035700`).
- **Target & Docking Context:** Rho-associated protein kinase 2 (`ROCK2`), `consensus_kcal = -10.006 kcal/mol` (`STABLE_BINDER`). ChEMBL (`CHEMBL1095777`) shows **0** recorded `ROCK2` bioactivities; primary on-target `ADRB2` potency is `EC50 = 11.0 nM` (`IC50 = 7.9 nM`).

## 2. Human Dosing, Bioavailability (`%F`), and PK Parameters
| Parameter | Value (FDA Label / EMA EPAR / PubMed) | Source |
| :--- | :--- | :--- |
| **Clinical Route & Dose** | **Inhaled dry powder only** (`75 µg` US; `110–300 µg` EU/combinations QD). No oral or OTC product. | FDA / EMA / PMID `27841152` |
| **Absolute Bioavailability (`%F`)** | **~43–45%** inhaled (composite of lung + swallowed GI absorption); **~22% oral `%F`** alone | FDA / EMA EPAR |
| **Tmax** | **15 minutes** post-inhalation | FDA / EMA / PMID `27841152` |
| **Plasma Protein Binding (`fu`)** | **94.1–96.2%** (EMA: `95.1–96.2%`; **`fu` ≈ 0.038–0.059**, midpoint **`0.05`**) | FDA / EMA EPAR |
| **Total `Cmax` (75 µg)** | **~150 pg/mL** (`0.382 nM` / `0.000382 µM`) | FDA Clinical Pharmacology |
| **Total `Cmax` (150 µg)** | Day 1: **200–253 pg/mL** (`0.51–0.64 nM`); Day 14 steady state: **~299 pg/mL** (`0.762 nM`) | FDA / EMA |
| **Total `Cmax` (300 µg)** | Day 1: **~518 pg/mL** (`1.32 nM`); Day 14 steady state: **~697 pg/mL** (`1.78 nM`) | FDA / EMA |
| **Unbound `Cmax,u` (`fu = 0.05`)** | **`0.019 nM`** (`75 µg`) → **`0.038 nM`** (`150 µg` SS) → **`0.089 nM`** (`300 µg` SS) | Calculated (`Cmax × 0.05 / 392.5`) |
| **Half-life & Accumulation** | Terminal `t1/2` **45.5–126 h**; effective `t1/2,acc` **40–56 h** (`41.3 h` in PMID `27841152`); SS by **Days 12–15** (`Racc AUC 2.9–3.8×`) | FDA / PMID `27841152` |
| **Distribution & BBB** | Very large `Vz` (**2,363–2,557 L** IV); **minimal/negligible BBB penetration** at therapeutic inhaled microgram doses | FDA / EMA EPAR |

*(Charcoal-block bioequivalence studies confirm GI-blocked vs non-blocked systemic equivalence at 150 µg, PMID `32045673`, and no clinically relevant PK interaction in triple combination or ethnic differences in Japanese/Caucasian/Chinese cohorts, PMID `33035700`, `33413291`, `27841152`.)*

## 3. Target Coverage Gap & ClinicalTrials.gov Check
- **Exposure vs. Potency Gap:** Even at the highest European steady-state dose (`300 µg` QD), unbound systemic `Cmax,u` is only **`0.089 nM`** (range `0.067–0.105 nM` for `fu` 0.038–0.059), and at the US `75 µg` dose it is **`0.019 nM`**. This is **>100× to >10,000× below** plausible biochemical/cellular `ROCK2` inhibition (`10 nM–10 µM`). Because indacaterol is designed for local pulmonary receptor occupancy, even its systemic `Cmax,u` sits >120× below its own `ADRB2` `EC50` (`11.0 nM`).
- **Dose-Escalation Ceiling:** Systemic dose escalation sufficient to achieve nanomolar-to-micromolar unbound `ROCK2` exposure is pharmacologically blocked by severe on-target $\beta_2$-adrenergic toxicity (tachycardia, arrhythmias, QTc prolongation, hypokalemia, LABA class risks).
- **ClinicalTrials.gov:** Registered studies are exclusively respiratory (COPD, asthma, bronchiectasis), e.g. `NCT00396604`, `NCT01682863`, `NCT00624286`, `NCT02634983`, `NCT02552160`, `NCT00792805`, `NCT04509661`. **No aging, longevity, or `ROCK2` trials exist.**

## 4. Verdict
**`PK_LOW_EXPOSURE`** — Systemic unbound human `Cmax` (`0.019–0.089 nM`) from microgram inhaled dosing is far too low for systemic `ROCK2` engagement, with negligible CNS/BBB exposure and a strict `ADRB2` cardiovascular safety ceiling against systemic dose escalation.