# Tier 1 Primary Audit: Praliciguat (`CHEMBL4297214`) vs. ROCK2 (`CHEMBL2973`)

## 1. Executive Summary & Regimen Classification
- **Verdict:** `UNCERTAIN_NEEDS_DATA`
- **Regimen Fit Classification:** `CHRONIC_DAILY_CANDIDATE` (mechanically supported by a 24–37 h human half-life and completed 12-week 20–40 mg QD Phase 2 trials, **conditional** on demonstrating direct biochemical ROCK2 inhibition at exposures below the sGC-driven vasodilatory hypotension threshold).
- **CAS & Commercial/OTC Availability:** CAS `1628730-49-3` (PubChem CID `86269973`; MW `534.4` g/mol, XLogP `3.9`, QED `0.3347`). Investigational Phase 2 clinical compound (IW-1973, Ironwood/Cyclerion); **not FDA-approved** and **not commercially available OTC** (research chemical supply only).

---

## 2. Target Novelty & Structural Rationale
- **Target:** Rho-associated protein kinase 2 (**ROCK2**, `CHEMBL2973`, UniProt `O75116`).
- **Computational Hit:** Consensus docking score `-10.079 kcal/mol` (`conf1 = -10.139 kcal/mol`, `conf2 = -10.018 kcal/mol`), `14` total contacts (`2` polar) within the ROCK2 ATP-binding/hinge cleft (`ILE98_A, GLY99_A, ARG100_A, GLY101_A, ALA102_A, ALA119_A, GLU140_A, ASP218_A, ALA231_A, ASP232_A`), low scaffold similarity to known actives (`max_tanimoto = 0.1622`). Molecular dynamics (`md_verdict`, `md_rmsd_mean_A`, `md_interaction_kcal`) has **not yet been executed** (`null`).
- **PubMed Novelty:** **High computational novelty, zero direct target validation.** No PubMed or EuropePMC publications report direct binding, `IC50`, or `Ki` of praliciguat (`IW-1973`) against ROCK2 (`O75116`). Preclinical literature (`PMID:29643251`, `PMID:31608671`, `PMID:31085647`) attributes praliciguat's antifibrotic and antihypertensive pharmacology strictly to **NO–sGC–cGMP** stimulation (which functionally opposes RhoA/ROCK signaling downstream rather than via direct ROCK2 kinase inhibition).

---

## 3. ChEMBL Pharmacology & Off-Target Profile
- **Primary Annotated Mechanism:** ChEMBL (`mec_id: 7828`) annotates `CHEMBL4297214` exclusively as a **soluble guanylate cyclase activator/stimulator** (`CHEMBL2111348`, `PMID:31608671`, `PMID:31858186`).
- **Bioactivity Records:** Only 1 potency record in ChEMBL: `EC50 = 550.0 nM` (`pChEMBL = 6.26`, assay `CHEMBL612545`), plus `T1/2 = 24.0 hr` (`CHEMBL612558`). No ChEMBL kinase panel or ROCK2 `IC50`/`Ki` data exist.

---

## 4. Human Oral Bioavailability, PK & Unbound Cmax vs. Affinity
- **Absorption & First-Pass ADME:** High oral absorption (`≥82%` absorbed in rat `[14C]` mass-balance studies, `PMID:32314550`), rapid uptake (`Tmax = 1 h` in rats, `1–4 h` in humans), and predominantly hepatic oxidative + glucuronidation clearance (`95.7%` fecal, `3.7%` urinary recovery in rats; highest exposure in liver/intestines/adipose, lowest in CNS).
- **Human Clinical PK:** In Phase 1/2 studies (`NCT02616861`, `PMID:31858186`), praliciguat (`15–40 mg QD`) displays dose-proportional PK, a low peak-to-trough ratio, and a terminal `t1/2` of `24–37 h` (`24.0 h` in ChEMBL).
- **Unbound Plasma Cmax vs. Affinity Gap:** Quantitative human total `Cmax` and exact unbound fraction (`fu`) were not explicitly reported in the retrieved abstracts, though human plasma protein binding is high (`~85–95%`, `fu ~ 0.05–0.15`). Because sGC stimulation (`EC50 = 550 nM`) produces dose-limiting systemic vasodilation at `40 mg QD`, unbound clinical plasma concentrations may fall short of engaging an unverified off-target kinase pocket unless direct ROCK2 `IC50`/`Ki` is confirmed in the low-nanomolar range.

---

## 5. Clinical Safety & Translational Risk
- **Completed Clinical Trials (`5` studies):** `NCT02616861` (Phase 1 healthy), `NCT02906579` & `NCT03091920` (Phase 2 T2D + hypertension), `NCT03217591` (Phase 2 DKD), `NCT03254485` (Phase 2 CAPACITY HFpEF).
- **Safety Profile:** No FDA black-box warning (`black_box_warning = 0` in ChEMBL) and no reported DILI, hERG, or carcinogenicity signals. However, predictable **vasodilatory adverse events** are prominent:
  - In **CAPACITY HFpEF** (`NCT03254485`, `PMID:33079154`, `40 mg QD × 12 wk`, n=181), praliciguat failed to improve peak `VO2` and increased **hypotension (`8.8%` vs `0%` placebo)**, **dizziness (`9.9%` vs `1.1%`)**, and **headache (`11%` vs `6.7%`)**, though overall SAEs were balanced (`10%` vs `11%`).
  - In **DKD Phase 2** (`NCT03217591`, `PMID:33328269`, `20–40 mg QD × 12 wk`, n=156), praliciguat missed its primary albuminuria endpoint (`P=0.17`; `PMID:43060567`) while lowering 24-h SBP by `-4 mmHg` (TEAEs `42%` vs `44%` placebo).
  - In **T2D + HTN Phase 2A** (`NCT03091920`, `PMID:31858186`, `40 mg QD × 14 d`, n=26), 1 SAE (upper GI hemorrhage) occurred and 24-h MAP dropped `-5 mmHg`. Class meta-analysis (`PMID:38523184`) also notes mild hypotension and anemia risk for sGC modulators.

---

## 6. Recommended Next Verification Steps
1. Run **MD simulation** (`100+ ns`) on the `CHEMBL4297214`–`O75116` (ROCK2) complex to verify pose stability.
2. Perform a **biochemical ROCK2 kinase `IC50`/`Ki` assay** (plus ROCK1/PKA/PKG counter-screen) to confirm whether direct inhibition occurs below human unbound `Cmax` at `20–40 mg QD` without sGC-mediated hypotension.