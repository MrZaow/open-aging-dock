## Executive Summary & Verdict

- **Candidate:** Cirtuvivint (`SM08502`, `CHEMBL4784318`, PubChem `CID 132056570`, CAS `2143917-62-6`)
- **Target:** Rho-associated protein kinase 2 (`ROCK2`, `CHEMBL2973`, UniProt `O75116`)
- **Verdict:** `REJECTED_CLINICAL_SAFETY`
- **Regimen Classification:** `REJECTED_CLINICAL_SAFETY` (unsuitable for either `CHRONIC_DAILY_CANDIDATE` or `INTERMITTENT_PULSE_ONLY` aging regimens)

Although cirtuvivint scores strongly in silico against `ROCK2` (`-10.202 kcal/mol`) and represents a structurally novel scaffold relative to known ROCK2 ligands (`max_tanimoto = 0.2637`), it is an investigational Phase 1/2 **oncology splicing-modulator** that potently inhibits `CLK1–4` (`IC50 3.6–30.9 nM`) and `DYRK1A/1B/2/4` (`IC50 4.7–86.4 nM`). In human Phase 1 evaluation (`NCT03355066`), continuous oral dosing caused Grade 3/4 hepatotoxicity (transaminase elevations), severe GI toxicity, and hematologic cytopenias, precluding anti-aging repurposing.

---

## 1. Computational Hit & Target Novelty (`ROCK2` / `O75116`)

- **Docking & Contacts:** Consensus score `-10.202 kcal/mol` (`conf1 = -10.494 kcal/mol`, `conf2 = -9.91 kcal/mol`), `15` total contacts (`1` polar) across ATP-pocket/hinge residues (`ALA119_A, ARG100_A, ASP218_A, ASP232_A, GLY101_A, ILE98_A, LEU123_A, LEU221_A, LYS121_A, MET172_A`). Molecular dynamics verification has not yet been performed (`md_verdict = null`).
- **Physicochemical Properties:** MW `427.5 g/mol`, `XLogP = 2.4`, `4` rotatable bonds, `QED = 0.5394`.
- **PubMed Novelty:** **0** PubMed records link `"SM08502"` or `"cirtuvivint"` to `ROCK2`, aging, or cellular senescence (`pubmed_novelty = []`, confirmed via NCBI E-utilities search). The 12 indexed PubMed papers focus exclusively on oncology, Wnt/alternative splicing modulation, and bioanalytical plasma quantification (`PMID:31560935`, `PMID:40938473`, `PMID:41340358`, `PMID:42610493`).

---

## 2. Pharmacology & Off-Target Liability (`ChEMBL` / Biochemical Profile)

*Note: Direct ChEMBL API queries for `CHEMBL4784318` timed out / returned HTTP 500 during lookup; biochemical selectivity below is sourced from published primary literature and reagent datasheets.*

- **Primary Mechanism (Massive Off-Target Liability for Aging):** Cirtuvivint is a first-in-class ATP-competitive pan-CLK/DYRK kinase inhibitor that suppresses SRSF phosphorylation, disrupts pre-mRNA alternative splicing, and downregulates Wnt/beta-catenin transcription (`PMID:31560935`, `PMID:42610493`).
- **Reported Biochemical `IC50` Values:**
  - `CLK1`: `7.1 nM`, `CLK2`: `3.6 nM`, `CLK3`: `30.9 nM`, `CLK4`: `4.3 nM`
  - `DYRK1A`: `4.7 nM`, `DYRK1B`: `22.4 nM`, `DYRK2`: `40.7 nM`, `DYRK4`: `86.4 nM`
  - Weak/negligible activity (`>1 uM` to `>10 uM`) against `DYRK3`, `CDK5`, `CK1epsilon`, and `GSK3beta`.
- **ROCK2 Activity:** Kinome profiling characterizes cirtuvivint as narrowly selective for the CMGC (`CLK`/`DYRK`) subfamily with no meaningful experimentally validated inhibition of `ROCK2` (`CHEMBL2973`, UniProt `O75116`).
- **Cytotoxicity:** Anti-proliferative across cancer cell lines and multi-cell-type patient-derived tumor spheroids (`IC90 = 0.2–10 uM`; `PMID:40938473`, `PMID:31560935`).

---

## 3. Human Oral Bioavailability, PK & Exposure vs. Affinity

- **Oral Bioavailability (`%F`):** High oral absorption in mice (`~91%` at `10 mg/kg` p.o., low-to-moderate clearance; `PMID:31560935`). Exact human `%F` and unbound fraction (`fu`) are not disclosed in peer-reviewed literature.
- **Human Clinical PK (`NCT03355066`, oral `10–80 mg` QD):** Dose-dependent increases in `Cmax` and `AUC`, `tmax ~ 3.3–5.9 h`, prolonged terminal half-life (`t1/2 > 24 h`) leading to `2- to 3.9-fold` accumulation upon repeated daily dosing.
- **Plasma Concentration & `Cmax` Context:** A validated FDA-compliant LC-MS/MS bioanalytical assay (`PMID:42610493`) covers `5–1000 ng/mL` (`~11.7 nM` to `2.34 uM` total plasma at MW `427.5 g/mol`). Exact per-cohort human unbound `Cmax` values are unpublished (the Phase 1 `NCT03355066` record was terminated for sponsor business reasons). However, PBMC pharmacodynamic assays confirmed on-target CLK/splicing inhibition at tolerated clinical doses, demonstrating that unbound systemic exposures exceed the low-nM `CLK`/`DYRK` threshold (`3.6–7.1 nM`) and would unavoidably trigger pan-splicing disruption before achieving safe `ROCK2` selectivity.

---

## 4. Clinical Safety & Regulatory / Commercial Status

- **Clinical Safety & DLTs (`NCT03355066`):**
  - **Hepatotoxicity (DILI signal):** Dose-limiting Grade 3/4 elevated liver function tests (ALT/AST transaminases).
  - **Gastrointestinal Toxicity:** Severe diarrhea (DLT), nausea, and vomiting; GI intolerability during continuous 28-day daily dosing required switching to intermittent oncology schedules (`5 days on / 2 days off`).
  - **Hematologic Toxicity:** Grade >=3 anemia (`<15%`), lymphopenia, and lower incidences of neutropenia and thrombocytopenia.
- **Active Clinical Trials:** Strictly advanced oncology indications (`NCT06856499` ovarian cancer with olaparib, `NCT07155200` SCLC with irinotecan, `NCT06484062` AML with ASTX727/venetoclax, `NCT07032285` soft-tissue sarcomas).
- **CAS & Availability:** CAS `2143917-62-6` is an unapproved investigational oncology drug—**not** available OTC or as a supplement. Sold exclusively as a laboratory research reagent (MedChemExpress `HY-137435`, `$320/5 mg`; Cayman Chemical `#46303`; AbMole `$270/5 mg`; APExBIO `BA3752`, `$288/5 mg`).

---

## 5. Regimen Fit Conclusion

**Classification: `REJECTED_CLINICAL_SAFETY`.** Global pre-mRNA splicing disruption (`CLK1–4` / `DYRK1A` `IC50` `3.6–22.4 nM`), Wnt pathway suppression, Phase 1 Grade 3/4 transaminase elevation (DILI), severe diarrhea, and cytopenias render cirtuvivint wholly incompatible with chronic or intermittent geroprotective `ROCK2` targeting.