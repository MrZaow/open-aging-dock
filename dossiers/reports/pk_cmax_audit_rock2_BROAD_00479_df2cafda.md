<!-- task_key=pk_cmax_audit:rock2_BROAD_00479 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=@MrZaow (gemini-flash) -->

# Clinical Pharmacokinetics Audit: Aticaprant (`rock2_BROAD_00479`)

## 1. Compound & Target Identity
- **Candidate:** Aticaprant (`JNJ-67953964`, `LY2456302`, `CERC-501`, `OpraKappa`)
- **Identifiers:** PubChem CID `44129648` | CAS `1174130-61-0` | ChEMBL `CHEMBL1921847`
- **Physicochemical Properties:** MW `418.5 g/mol`, XLogP `5.0`, Rotatable Bonds `6`
- **Canonical Pharmacology:** Potent, selective, centrally penetrant $\kappa$-opioid receptor (KOR, `CHEMBL237`) antagonist (`Ki = 0.597–0.949 nM`; `Kb = 0.81–0.813 nM`), with ~20–30× selectivity over $\mu$-opioid (`CHEMBL233`, `Ki = 16.4–22.7 nM`) and >100× selectivity over $\delta$-opioid (`CHEMBL236`, `Ki = 122–166 nM`).
- **Audited Target (`ROCK2`):** Flagged computationally as a `STABLE_BINDER` (`consensus_kcal = -10.569 kcal/mol`, corresponding to a theoretical `Kd ≈ 18 nM` at 298 K). No experimental ROCK2 `IC50`/`Ki` or kinase-panel inhibition data exist for aticaprant in ChEMBL (`CHEMBL1921847`) or PubMed.

---

## 2. Human Dosing, Bioavailability (`%F`), and Plasma PK
- **Clinical Dosing Regimen:** Standard Phase 2/3 oral regimen is **10 mg once daily (QD)** (`NCT05455684`, `NCT05550532`, `NCT06514742`, `NCT05518149`; also `10 mg/day` in `PMID 28857070`, `15 mg QD` in `NCT02641028`/`PMID 31240842`). Healthy volunteer SAD/MAD trials tested `2–60 mg` single doses and `2, 10, 35 mg QD` multiple doses (`PMID 24619932`).
- **Oral Bioavailability (`%F`):** **~25%** (`F = 25%` reported in Rorick-Kehn et al., `PMID 24071566`; a human `[14C]`-aticaprant ADME/mass-balance study `NCT05197062` is completed, though no separate human IV-vs-PO `%F` is published in abstracts).
- **Absorption & Elimination (`PMID 24619932`):** Rapid oral absorption (`Tmax = 1–2 h`), terminal half-life `t1/2 ≈ 30–40 h`, dose-proportional `Cmax` and `AUC` (`2–60 mg`), reaching steady state in `6–8 days` of QD dosing.
- **Total Peak Plasma Concentration (`Cmax`):**
  - **Measured steady-state (15 mg QD × 8 days, 2 h post-dose):** **`45.22 ± 15.87 ng/mL`** = **`108.1 ± 37.9 nM`** (`PMID 31240842` / `PMC9148540`).
  - **Estimated steady-state at 10 mg QD** (dose-proportional scaling): **`~30.1 ng/mL` (`~72 nM`)**; single-dose 10 mg `Cmax` is ~3–4× lower (`~11–15 ng/mL`, `~26–36 nM`, per `PMC9148540` citing `PMID 26628406`).
  - **Estimated steady-state at 35 mg QD** (top MAD dose): **`~105 ng/mL` (`~252 nM`)**.
- **Protein Binding (`fu`) & Unbound `Cmax`:**
  - Exact numerical human plasma protein binding (`fu`) is **not disclosed** in public ChEMBL/PubMed records (investigational drug; no FDA/EMA label), though literature notes **high plasma protein binding** consistent with `XLogP = 5.0`.
  - Under standard high-PPB bounds (`fu = 0.01–0.05` [95–99% bound]), **unbound steady-state `Cmax` is ~0.7–3.6 nM at 10 mg QD** and **~1.1–5.4 nM at 15 mg QD** (and remains **`≤10.8 nM`** even if `fu` were as high as `0.10`).
- **BBB Penetration (Human PET Verified):**
  - Excellent CNS penetration confirmed by `[11C]LY2795050` PET in 13 healthy humans (`PMID 26628406`, Naganawa et al. 2016): a single `10 mg` oral dose nearly saturated brain KORs at `2.5 h` (`rmax = 93%`) with `>72%` occupancy sustained at `24 h`, and a total plasma `IC50` for central KOR occupancy of **`0.58–0.65 ng/mL` (`1.39–1.55 nM`)** (or `0.83 ng/mL = 1.98 nM` if `rmax = 100%`).

---

## 3. Potency Comparison & ClinicalTrials.gov Audit
- **Exposure vs. Target Potency:** While single-digit nanomolar unbound exposure (`~0.7–5.4 nM`) readily saturates aticaprant's native target KOR (`Ki ≈ 0.60–0.95 nM`), it falls **well short** of plausible ROCK2 potency: even an idealized translation of `-10.569 kcal/mol` (`Kd ≈ 18 nM`) exceeds unbound `Cmax` at `10 mg QD` by ~5–25×, and unoptimized kinase off-target `IC50`s typically lie in the `100 nM – >1 µM` range (>20–1,000× above unbound `Cmax`). Dose escalation (`≥25–60 mg`) is also constrained by emerging $\mu$-opioid receptor antagonism (`PMID 25637376`).
- **ClinicalTrials.gov & Aging Relevance (17 total trials):**
  - **0 trials** investigate aging, longevity, fibrosis, vascular/cardiovascular aging, or neurodegeneration. All 17 trials target MDD/anhedonia, substance use (smoking, cocaine, alcohol), anxiety, schizophrenia, or healthy PK/TQT/ADME (`NCT05197062`, `NCT05387759`, `NCT04791332`).
  - **3 trials include Older Adults:** `NCT05518149` (Phase 3 MDD, 18–74 yrs, `TERMINATED` Mar 2025), `NCT05455684` (Phase 3 MDD, 18–74 yrs, `COMPLETED`), and `NCT01232439` (Phase 1 PET, 18–65 yrs, `COMPLETED`).
  - **Safety Context:** The Phase 3 VENTURA MDD program (`NCT06514742`, `NCT05518149`, `NCT06635135`) was discontinued in March 2025 for **insufficient efficacy**, with the sponsor reporting aticaprant was well-tolerated with no new safety signals (consistent with `PMID 24619932` and `PMID 28857070`).

---

## 4. Verdict: `PK_LOW_EXPOSURE`
Aticaprant is safe, CNS-penetrant, and chronically dosed at `10 mg QD` (`%F ≈ 25%`, `t1/2 = 30–40 h`), but its modest oral dose and high lipophilicity (`XLogP = 5.0`) yield low total steady-state `Cmax` (`~72 nM` at `10 mg QD`; `108.1 nM` measured at `15 mg QD`) and single-digit nanomolar unbound `Cmax` (`~0.7–5.4 nM`, `fu` undisclosed). This exposure is insufficient to engage an unvalidated off-target such as ROCK2 without losing selectivity at higher doses.