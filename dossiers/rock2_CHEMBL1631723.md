# Primary Audit: PROGERININ (`CHEMBL1631723`) vs. ROCK2 (`CHEMBL2973` / UniProt `O75116`)

## 1. Executive Summary & Verdict
- **Audit Verdict:** `UNCERTAIN_NEEDS_DATA`
- **Regimen Fit Classification:** `CHRONIC_DAILY_CANDIDATE` *(provisional — contingent on experimental ROCK2 potency and human PK verification)*
- **Candidate:** Progerinin (`CHEMBL1631723`; synonyms `SLC-D011`, `KC-3`, `KC3`; PubChem `CID 46220467`; CAS `2249696-72-6`)
- **SMILES:** `CC1(C)Oc2cc3oc(=O)ccc3cc2C[C@@H]1OC/C=C/c1ccccc1`
- **Target:** Rho-associated protein kinase 2 (`ROCK2`, `CHEMBL2973`, UniProt `O75116`)

Progerinin is a Phase 2 investigational oral progerin–lamin A binding inhibitor (`PMID:33398110`, `PMID:37174632`) showing strong predicted binding to `ROCK2` (`-10.368 kcal/mol`) and high structural novelty (`max_tanimoto = 0.191`; `0` PubMed hits linking Progerinin/`SLC-D011` to `ROCK2`). However, `0` nM `IC50`/`Ki` records exist in ChEMBL, molecular dynamics (`md_verdict`) has not yet been performed, and quantitative human oral bioavailability (`%F`) and unbound plasma `Cmax` from completed trials (`NCT04512963`, `NCT06775041`) remain unpublished (`hasResults: False`).

---

## 2. Structural & Docking Profile
- **Consensus Docking Score:** `-10.368 kcal/mol` (`conf1`: `-10.423 kcal/mol`; `conf2`: `-10.313 kcal/mol`)
- **Interaction Footprint:** `15` total contacts, `1` polar contact
- **Contacting Residues (`O75116` / ROCK2):** `ALA102_A`, `ALA119_A`, `ARG100_A`, `ASP218_A`, `ASP232_A`, `GLU170_A`, `LEU221_A`, `LYS121_A`, `MET169_A`, `MET172_A`
- **Physicochemical & Drug-Likeness Metrics:** MW `362.4` Da, `XLogP 4.6`, `4` rotatable bonds, `QED 0.6363`, `max_tanimoto 0.191`
- **MD Validation:** `null` (no `md_rmsd_mean_A` or `md_interaction_kcal` available; requires MD simulation to confirm binding-pose stability given only `1` polar contact and high lipophilicity).

---

## 3. PubMed Novelty & ChEMBL Pharmacology
- **Target Novelty (`ROCK2`):** `0` PubMed publications associate Progerinin or `SLC-D011` with `ROCK2`, `ROCK`, or Rho-associated kinase (`pubmed_novelty = 0`).
- **Known Mechanism:** Progerinin was chemically optimized from `JH4` to selectively inhibit the progerin–lamin A interaction, ameliorating premature senescence phenotypes and cardiac abnormalities in Hutchinson-Gilford Progeria Syndrome (HGPS) models (`PMID:33398110`, `PMID:37174632`).
- **ChEMBL Bioactivity (`CHEMBL1631723`):** `0` quantitative potency (`nM` `IC50`/`Ki`/`Kd`) records and `0` annotated mechanisms of action in ChEMBL. Only `2` non-potency assay entries exist: `CHEMBL612656` (B16-F10 inhibition: `33.8%`) and `CHEMBL612558` (ADMET activity: `-12.53%`).
- **Off-Target Kinase Risk:** No broad kinome or `ROCK1`/`ROCK2` selectivity panel data are publicly reported in ChEMBL or PubMed.

---

## 4. Human Oral Bioavailability (%F), PK & Exposure vs. Affinity
- **Oral Formulation & Clinical Dosing:** Although ChEMBL metadata flags `oral: False` (`max_phase: 2.0`), Progerinin is formulated for oral delivery across three clinical trials (PRG Science & Technology):
  - `NCT04512963` (Phase 1 SAD/MAD + food-effect in healthy volunteers, `COMPLETED`): `100 mg/g` oral nano-suspension (reported up to `2400 mg`).
  - `NCT06775041` (Phase 2a in HGPS ± lonafarnib, `COMPLETED`): `250 mg` / `350 mg` oral sachets dosed at `500 mg` to `1500 mg` daily by body weight.
  - `NCT05847179` (Phase 2 in Werner syndrome BMD loss, `RECRUITING`): twice-daily oral dosing for `~1 year`.
- **PK & Exposure Gap:** All three ClinicalTrials.gov records show `hasResults: False`. Quantitative human oral `%F`, first-pass hepatic/gut extraction, plasma protein binding (`fu`), and unbound plasma `Cmax` (nM/µM) at `500–1500 mg/day` are **undisclosed**. Given high lipophilicity (`XLogP 4.6`) requiring nano-suspension/sachet formulations, unbound systemic `Cmax` cannot be reliably benchmarked against a putative `nM`–`µM` `ROCK2` `IC50`/`Ki`.

---

## 5. Clinical Safety, Commercial Status & Next Steps
- **Safety & Toxicology:** Preclinical evaluation (`PMID:33398110` and sponsor disclosures) reported absence of severe `hERG` channel inhibition, favorable microsomal/CYP stability, and no severe toxicity in rodent and dog studies. Progression through Phase 1 (`NCT04512963`), Phase 2a (`NCT06775041`), and a 1-year BID Phase 2 trial (`NCT05847179`) indicates acceptable short-term tolerability without known black-box warnings or DILI flags, supporting a provisional `CHRONIC_DAILY_CANDIDATE` regimen fit.
- **CAS & Availability:** Verified CAS `2249696-72-6` (`CID 46220467`). Progerinin is an investigational Phase 2 clinical agent—**not** FDA/EMA-approved and **not** available OTC (sold only as a research biochemical).
- **Critical Data Needed to Upgrade:**
  1. Experimental `ROCK2` (`O75116`) biochemical kinase assay (`IC50`/`Ki` in `nM`–`µM`) and `ROCK1` selectivity counter-screen.
  2. Tier 2 MD simulation (`md_rmsd_mean_A`, `md_interaction_kcal`) of the `CHEMBL1631723`–`ROCK2` complex.
  3. Disclosure of human `%F`, `fu`, and unbound `Cmax` from `NCT04512963` / `NCT06775041`.