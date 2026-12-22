## Tier 1 Primary Audit: AZD9668 (Alvelestat) on NLRP3

### 1. Candidate & Target Identity
- **Compound:** AZD9668 (Alvelestat, MPH966; `BROAD_00556`), **ChEMBL:** `CHEMBL3617964` (`max_phase = 2.0`, `black_box_warning = 0`), **PubChem CID:** `46861623`, **CAS:** `848141-11-7`
- **Physicochemical Profile:** MW `545.5 g/mol`, XLogP `2.5`, `6` rotatable bonds, QED `0.3977`
- **Target:** NACHT, LRR and PYD domains-containing protein 3 (NLRP3; **ChEMBL:** `CHEMBL1741208`, **UniProt:** `Q96P20`)
- **Commercial / Regulatory Status:** Investigational Phase 2 clinical candidate (originated by AstraZeneca; not FDA/EMA approved and **not available OTC**). Commercially purchasable as a research chemical via CAS `848141-11-7`.

### 2. Computational Binding & Target Novelty
- **Docking & MD Stability:** Strong consensus affinity of `-10.072 kcal/mol` (`conf1 = -10.12 kcal/mol`, `conf2 = -10.024 kcal/mol`) with `16` contacts and `3` polar interactions. Molecular dynamics classified AZD9668 as a **`STABLE_BINDER`** (mean RMSD `1.088 Å`, interaction energy `-28.45 kcal/mol`).
- **Binding Site:** Contacts `ALA227_A, ALA228_A, ARG351_A, ARG578_A, ILE411_A, ILE574_A, LEU413_A, MET661_A, PHE410_A, PRO352_A`, spanning the canonical NLRP3 NACHT allosteric/Walker-A pocket.
- **Structural & Literature Novelty:** Low similarity to known NLRP3 ligands (`max_tanimoto = 0.2549`). Direct PubMed search `(AZD9668 OR alvelestat OR MPH966) AND (NLRP3 OR inflammasome)` returned **0 hits**, establishing high literature novelty for direct NLRP3 binding. Biologically, neutrophil elastase (NE) and NETs amplify NLRP3/IL-1β signaling, and AZD9668 lowered BAL IL-1β in smoke-exposed rodents (`PMID:21791628`) and inflammatory cytokines (IL-6, IL-8, RANTES) in bronchiectasis (`PMID:23433769`), though direct NLRP3 engagement has never been tested.

### 3. Known Pharmacology & Off-Target Confounding
- **Primary Target:** Potent, rapidly reversible, selective inhibitor of human neutrophil elastase (`CHEMBL248` / ELANE): **Ki = `12.0 nM`** (`CHEMBL3616465`), **IC50 = `12.0 nM`** (`CHEMBL4261628`; >600-fold selectivity over related serine proteases such as cathepsin G and proteinase 3, `PMID:21791628`).
- **Screening Data:** Inactive against SARS-CoV-2 (`IC50 > 20 uM`, `CHEMBL4651402`) and HDAC6 (`CHEMBL1865`).
- **Assay Risk:** Because NE inhibition (`12 nM`) independently attenuates neutrophil-driven IL-1β maturation, cell-based inflammasome assays must use NE-free or purified NLRP3 ATPase readouts to prove on-target NLRP3 activity.

### 4. Human PK, Oral Bioavailability & Exposure vs. Predicted Affinity
- **Human Oral PK (`PMID:23391369`, `NCT01034982`, `NCT01147549`):** Evaluated across 107 healthy volunteers and 18 COPD patients (single doses up to `150 mg`; multiple doses up to `70 mg` BID for 14 days). PK is dose-linear with rapid absorption (`Tmax = 0.5–1.5 h`), short half-life requiring BID dosing, steady state by Day 2 without accumulation, and `~40%` excreted renally as unchanged parent drug (consistent with substantial human oral absorption; preclinical sources cite `~35–42%` oral `%F`, `t1/2 ~2.8–3.5 h`).
- **Exposure vs. Affinity Gap:** At the standard Phase 2 dose of **`60 mg` BID**, AZD9668 achieves maximal (`>90%`) ex vivo inhibition of whole-blood NE (`Ki/IC50 = 12 nM`, `PMID:23391369`). However, exact quantitative human total/unbound `Cmax` and human plasma protein binding (`>98%` reported in preclinical summaries) are not reported in open abstracts. If true NLRP3 affinity matches the docking estimate (~41 nM at 298 K) or is weaker (sub-µM to µM), unbound human `Cmax` at `60 mg` BID may be borderline or sub-therapeutic for direct NLRP3 occupancy.

### 5. Clinical Safety & Regimen Classification
- **Safety Profile:** Clean human Phase 1/2 safety across COPD, bronchiectasis, and T2D trials (`NCT00769119`, `NCT00949975`, `NCT02597101`, `PMID:23391369`, `PMID:23433769`, `PMID:22458939`, `PMID:26043724`). Adverse events were comparable to placebo up to `70 mg` BID (`PMID:23391369`); `black_box_warning = 0` (`CHEMBL3617964`), with no reported DILI, hERG, or cytotoxicity liabilities in clinical studies.
- **Regimen Fit:** **`CHRONIC_DAILY_CANDIDATE`** (oral BID regimen required due to short half-life; investigational Rx status, non-OTC).

### 6. Verdict Rationale
**`PROMISING_NOVEL`** — AZD9668 is a novel (`0` PubMed NLRP3 hits, `max_tanimoto = 0.2549`), MD-stable (`1.088 Å` RMSD, `-10.072 kcal/mol`) NLRP3 NACHT-pocket candidate with established Phase 2 oral tolerability and PK. Tier 2/wet-lab priority: measure direct purified NLRP3 ATPase / NE-independent inflammasome `IC50` and verify unbound human `Cmax` at `60 mg` BID.