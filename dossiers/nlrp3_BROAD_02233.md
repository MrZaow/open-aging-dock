# Primary Scientific Audit: INCB-003284 (`BROAD_02233`) on NLRP3 (`CHEMBL1741208`)

## 1. Executive Summary & Audit Verdict
- **Verdict:** `UNCERTAIN_NEEDS_DATA`
- **Regimen Fit Classification:** **`INTERMITTENT_PULSE_ONLY`** (provisional, contingent on target validation and human PK disclosure; **not** cleared as a `CHRONIC_DAILY_CANDIDATE` due to potent `3.7 nM` CCR2-driven monocyte-trafficking blockade and absent public Phase 2 safety/PK datasets, though not `REJECTED_CLINICAL_SAFETY` given its clean hERG margin and Phase 2 advancement).
- **Chemical Identity & Commercial Status:** **INCB-003284** (`INCB3284`, `INCB003284`; PubChem `CID 11527661`; CAS `887401-92-5`; MW `520.5 g/mol`, XLogP `2.8`, 7 rotatable bonds; ChEMBL stereoisomer/salt entries `CHEMBL1963131`, `CHEMBL1951778`, `CHEMBL1951790`). Developed by Incyte as a Phase 2 clinical candidate, it is **not an approved drug and not commercially available OTC** (available only as a research-grade chemical probe).

---

## 2. Target Novelty & In Silico Binding Assessment (`CHEMBL1741208`)
- **Literature Novelty:** PubMed/EuropePMC searches confirm **zero prior publications** linking `INCB-003284` / `INCB3284` to direct **NLRP3** (`CHEMBL1741208`) binding or inflammasome inhibition (`pubmed_novelty: []`). Published anti-inflammatory effects of INCB3284 (e.g., hemorrhagic shock fluid-sparing in rats, `PMID:35620770`, `PMID:37071651`, `PMID:42275308`) are attributed to **CCR2** antagonism and modulation of CCL2-driven macrophage recruitment (`PMID:39014433`, `PMID:39525574`).
- **In Silico Docking & MD Profile:**
  - **Consensus Docking:** `-9.876 kcal/mol` (`conf1: -9.829 kcal/mol`, `conf2: -9.922 kcal/mol`), QED `0.519`, and low structural similarity to known NLRP3 ligands (`max_tanimoto = 0.2178`).
  - **Binding Pocket Contacts:** `15` total contacts (`5` polar) across `ALA227_A, ALA228_A, ARG578_A, ASP662_A, GLY229_A, ILE411_A, LEU413_A, MET408_A, PHE575_A, PRO352_A`.
  - **Molecular Dynamics:** `STABLE_BINDER` with mean RMSD `2.895 Å` and MM/MD interaction energy `-38.28 kcal/mol`.
- **Gap:** Direct biochemical NLRP3 ATPase/ASC-speck/IL-1β enzymatic and cellular target-engagement assays (independent of CCR2 signaling) are completely lacking.

---

## 3. Canonical Pharmacology & Off-Target Profile (ChEMBL)
INCB-003284 is a potent, selective human **CCR2 (`CHEMBL4015`)** antagonist (`PMID:24900329`, `CHEMBL1951778`, `CHEMBL1963131`):
- **CCR2 Potency:**
  - `[125I]MCP-1` binding displacement (human PBMC): `IC50 = 3.7 nM`
  - MCP-1-induced chemotaxis antagonism (human PBMC): `IC50 = 4.7 nM`
  - CCR2-mediated ERK phosphorylation inhibition: `IC50 = 2.6 nM`
  - CCR2-mediated intracellular Ca2+ mobilization inhibition: `IC50 = 6.0 nM`
- **Selectivity Panel:** No significant activity (`IC50 > 1 uM`) at `CCR1` (`CHEMBL2413`), `CCR3` (`CHEMBL3473`), `CCR5` (`CHEMBL274`), `CXCR3` (`CHEMBL4441`), or `CXCR5` (`CHEMBL1075315`), and minimal activity against SARS-CoV-2 3CL-Pro (`7.99–15.93%` at `20 uM`) or HDAC6 (`CHEMBL1865`, no inhibition).
- **Repurposing Selectivity Liability:** Because `INCB-003284` saturates `CCR2` at low-nanomolar concentrations (`2.6–6.0 nM`), any systemic exposure required to engage an unvalidated secondary NLRP3 binding site will inevitably cause near-complete `CCR2` blockade, confounding macrophage-dependent cellular readouts and suppressing physiological monocyte recruitment.

---

## 4. Human Bioavailability (%F), PK & Unbound Cmax vs. Affinity
- **Bioavailability & Clearance:** Preclinical studies demonstrated acceptable oral bioavailability (`%F`) in rodents and non-human primates (`PMID:24900329`), with mouse oral exposure `AUC/dose = 617.0 nM·hr` at `10 mg/kg PO` (`CHEMBL1951778`). Exact numeric human `%F`, Phase 1/2 oral doses (mg), and human `Cmax` are **not publicly reported** (`clinical_trials_count = 0`).
- **Human Half-Life & Plasma Protein Binding:** Human clinical trials established an elimination half-life of **`T1/2 = 15 h`**, supporting once-daily (`QD`) oral dosing (`PMID:24900329`). Human serum free fraction is **`Fu = 0.58`** (`58%` unbound at `1–10 uM`, `PMID:24900329` / `CHEMBL1951778`; AstraZeneca equilibrium dialysis in `CHEMBL1963131` measured `78.79%` bound, `Fu ≈ 0.21`).
- **PK/PD Exposure Gap:** Without published human clinical `Cmax` or an experimentally measured NLRP3 `IC50`/`Kd`, unbound target coverage cannot be established. Therapeutic dosing optimized for `3.7 nM` CCR2 antagonism typically yields low-nanomolar unbound plasma concentrations, which may be insufficient for a putative secondary NLRP3 site without inducing chronic CCR2 immunosuppression.

---

## 5. Clinical Safety, Metabolism & Toxicology
- **Cardiac Safety (`CHEMBL240`):** Weak hERG channel inhibition (`IC50 = 84 uM`, `PMID:24900329`; `7.7%` inhibition at `10 uM` by patch clamp in `CHEMBL1951778`), providing a >10,000-fold margin over primary `CCR2` potency.
- **CYP / Metabolic Profile:** No significant inhibition (`IC50 > 25,000 nM` / `> 25 uM`) of `CYP1A2` (`CHEMBL3356`), `CYP2C9` (`CHEMBL3397`), or `CYP2C19` (`CHEMBL3622`); metabolized via `CYP3A4` (`CHEMBL340`, N-dealkylation) and `CYP2D6` (`CHEMBL289`, O-demethylation). No FDA black-box warning (`black_box_warning = 0` in ChEMBL), and GLP rodent/primate toxicology supported Phase 1/2 clinical entry (`PMID:24900329`).
- **Unresolved Safety Gaps:** No public Phase 2 clinical trial efficacy, DILI, or long-term human infection/safety datasets are indexed on ClinicalTrials.gov or PubMed (`clinical_trials_count = 0`).

---

## 6. Next-Step De-Risking Requirements
1. **Biochemical & Cellular Validation:** Test INCB-003284 (`CAS 887401-92-5`) in cell-free NLRP3 ATPase/oligomerization assays and `Ccr2-/-` vs. wild-type BMDM inflammasome (Nigericin/ATP IL-1β) assays to rule out indirect CCR2 effects.
2. **Human PK Retrieval:** Obtain Phase 1/2 human oral `%F`, dose-escalation `Cmax`, and adverse-event/DILI readouts before considering any systemic repurposing.