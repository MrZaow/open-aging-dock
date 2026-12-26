# Tier 1 Primary Audit: Aticaprant (`BROAD_00479`) vs. ROCK2 (`CHEMBL2973`)

## 1. Identity & Structural / MD Summary
- **Compound**: Aticaprant (synonyms: `JNJ-67953964`, `LY2456302`, `CERC-501`, `OpraKappa`)
- **Identifiers**: `CHEMBL1921847` | PubChem CID `44129648` | CAS `1174130-61-0` | MW `418.51 Da` | ALogP `5.67` | QED `0.561`
- **Target**: Rho-associated protein kinase 2 (`ROCK2`, `CHEMBL2973`, UniProt `O75116` / `ROCK2_HUMAN`)
- **In Silico Docking & MD**: Consensus affinity `-10.569 kcal/mol` (`conf1: -10.698 kcal/mol`, `conf2: -10.440 kcal/mol`); `max_tanimoto = 0.2222` (novel scaffold vs. known ROCK2 ligands); `15` binding-site contacts (`2` polar) involving `ILE98_A, GLY99_A, ARG100_A, GLY101_A, ALA102_A, GLY104_A, ALA119_A, ASP218_A, ALA231_A, ASP232_A`. Molecular dynamics confirms `STABLE_BINDER` (`md_rmsd_mean_A = 1.352 Å`, `md_interaction_kcal = -37.73 kcal/mol`).

## 2. PubMed Novelty & ChEMBL Pharmacology
- **PubMed Novelty**: **0 publications** link aticaprant (`LY2456302` / `JNJ-67953964` / `CERC-501`) to `ROCK2` or Rho-associated kinases, confirming a novel computational repurposing hypothesis.
- **Known Primary Pharmacology (`CHEMBL1921847`, 62 activity records, Max Phase 3)**: Potent, selective kappa-opioid receptor (`CHEMBL237`) antagonist with `Ki = 0.597–0.949 nM`, `Kb = 0.813 nM`, and `pChEMBL = 9.02–9.22` (`PMID:21958337`, `PMID:23360448`).
- **Known Off-Targets**:
  - Mu-opioid receptor (`CHEMBL233`): `Ki = 16.4–22.7 nM`, `Kb = 17.4–40.1 nM` (~24–30-fold selectivity; `PMID:21958337`, `PMID:23360448`, `PMID:39019223`).
  - Delta-opioid receptor (`CHEMBL236`): `Ki = 122.0–166.0 nM`, `Kb = 2.12–110.0 nM` (`PMID:21958337`, `PMID:23360448`).
  - No kinase, `ROCK2`, or `hERG` bioassay records exist for `CHEMBL1921847` in ChEMBL.

## 3. Oral Bioavailability, Human PK & Clinical Dose Realism
- **Oral Absorption & Formulation**: Oral bioavailability is `F = 25%` (`PMID:24071566`) with rapid absorption (`Tmax = 1–2 h`) and dose-proportional plasma exposure across `2–60 mg` single and `2–35 mg` multiple once-daily oral doses in humans (`PMID:24619932`). Terminal half-life is `t1/2 ≈ 30–40 h`, reaching steady state in `6–8 days` (`PMID:24619932`). Standard oral dosing penetrates the blood-brain barrier effectively without requiring liposomal, phytosomal, or sublingual delivery.
- **Clinical Exposure vs. Predicted ROCK2 Affinity**: In human PET occupancy studies (`0.5–25 mg`, `PMID:26628406`), central KOR occupancy `IC50` was `0.58–0.83 ng/mL` (`~1.4–2.0 nM` total plasma at MW `418.51 Da`), and a `10 mg` oral dose nearly saturated central KOR (`73–94%` occupancy; `PMID:39019223`). Preclinical rat PK (`CHEMBL3259577`, `PMID:24690494`) showed `Cmax = 227.0–798.07 nM`. Exact human unbound fraction (`fu,p`) and absolute human `Cmax` at `10 mg/day` (`NCT06514742`) are not disclosed in retrieved public abstracts; given high lipophilicity (`ALogP = 5.67`), unbound human plasma `Cmax` at `10 mg/day` is likely sub-nanomolar to low-nanomolar. Thus, while predicted docking (`-10.569 kcal/mol`) suggests high affinity, biochemical `ROCK2` `IC50`/`Ki` and human `fu,p` remain unverified, and potent KOR antagonism (`Ki < 1 nM`) will dominate in vivo pharmacology at clinical doses.

## 4. Safety Profile & Regimen Classification
- **Clinical Safety**: Across Phase 1, Phase 2, and Phase 3 trials (`NCT02641028`, `NCT04791332`, `NCT07615426`, `NCT06514742`), aticaprant was well tolerated with mild adverse events, no serious adverse events, no cognitive-motor impairment or ethanol PK interaction up to `35 mg` MAD / `60 mg` SAD (`PMID:24619932`, `PMID:26628406`, `PMID:38969753`, `PMID:39019223`), and no reported hERG, DILI, black-box, or cytotoxic liabilities. The Phase 3 VENTURA MDD program (`NCT06514742`, `10 mg` adjunctive) was discontinued in March 2025 due to insufficient efficacy rather than safety concerns.
- **Regimen Fit**: **`CHRONIC_DAILY_CANDIDATE`** (supports once-daily oral dosing via `t1/2 = 30–40 h` and multi-week Phase 2/3 tolerability at `10 mg` QD, contingent on confirming ROCK2 potency within the safe KOR-tolerated exposure window).

## 5. Commercial & OTC Access
- **CAS Number**: `1174130-61-0` (verified).
- **Availability**: Readily purchasable as a research reagent from commercial biochemical suppliers (MedChemExpress, Selleckchem, MedKoo, InvivoChem). **Not available OTC and not an approved generic drug** (discontinued clinical candidate).

## 6. Recommended Tier 2 Validation
1. Measure biochemical `ROCK2` (`O75116`) `IC50`/`Ki` (and `ROCK1` selectivity) in vitro.
2. Quantify human `fu,p` and unbound `Cmax` at `10–35 mg` QD to assess whether ROCK2 inhibition occurs below or without unacceptable CNS KOR/MOR (`Ki = 0.60–22.7 nM`) off-target effects.