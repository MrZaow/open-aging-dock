## Primary Scientific Audit: Elopiprazole (`CHEMBL292187`) vs. Soluble Epoxide Hydrolase (`EPHX2` / `CHEMBL2409`)

**Regimen Fit Classification:** `REJECTED_CLINICAL_SAFETY`  
**Overall Verdict:** `REJECTED_CLINICAL_SAFETY`

---

### 1. Target & Novelty Assessment (PubMed & Structural Docking)
- **Target:** Soluble epoxide hydrolase (sEH / `EPHX2`, `CHEMBL2409`, UniProt `P34913`, Bifunctional epoxide hydrolase 2).
- **PubMed Novelty:** A PubMed query for `elopiprazole` / `DU 29894` returned only two indexed articles (`PMID:7756102`, 1995; `PMID:33762960`, 2021), and **zero** publications linking elopiprazole to `EPHX2` or soluble epoxide hydrolase. The chemical scaffold is structurally novel relative to known sEH inhibitors (`max_tanimoto = 0.1429`).
- **In Silico Pose:** Consensus docking predicts `-11.079 kcal/mol` (`conf1: -10.887 kcal/mol`, `conf2: -11.27 kcal/mol`) with `10` total contacts (`2` polar) engaging key sEH active-site residues (`ASP335_A`, `TYR383_A`, `TYR466_A`, `TRP336_A`, `TRP525_A`, `MET339_A`, `MET419_A`, `LEU408_A`, `LEU499_A`, `VAL498_A`). However, **no experimental `EPHX2` `IC50`/`Ki` or molecular dynamics validation (`md_verdict: null`) exists**.

---

### 2. Known Pharmacology & Off-Target Liability (`ChEMBL292187`)
Elopiprazole (`DU 29894`, `CAS 115464-77-2`, PubChem `CID:208917`) is a discontinued phenylpiperazine atypical antipsychotic (`max_phase: 2.0` in ChEMBL, `clinical_trials_count: 0` on ClinicalTrials.gov). Curated ChEMBL bioactivity data demonstrate sub-nanomolar to low-nanomolar potency at central monoaminergic receptors:
- **Dopamine D2 receptor (`CHEMBL217`, `CHEMBL339`):** `Ki = 0.42 nM` (`pChEMBL = 9.38`) and `Ki = 0.45 nM` (`pChEMBL = 9.35`)
- **Serotonin 5-HT1A receptor (`CHEMBL214`):** `Ki = 1.5 nM` (`pChEMBL = 8.82`, agonist)
- **Serotonin 5-HT2 receptor (`CHEMBL2093870`):** `Ki = 120.0 nM` (`pChEMBL = 6.92`)
- **Alpha-1 adrenergic receptor (`CHEMBL1907610`):** `Ki = 220.0 nM` (`pChEMBL = 6.66`)
- **SARS-CoV-2 (`CHEMBL4303835`):** `EC50 = 1100.0 nM` (`pChEMBL = 5.96`)

Any hypothetical `EPHX2` inhibition would face an extreme selectivity barrier against `0.42 nM` D2 antagonism and `1.5 nM` 5-HT1A agonism.

---

### 3. Human Oral Bioavailability, PK & Unbound Exposure vs. Affinity
- **Physicochemistry:** `MW = 375.45 g/mol`, `XLogP = 4.3` (ChEMBL `ALogP = 4.89`), `PSA = 35.41 Å²`, `HBD = 1`, `HBA = 3`, `QED = 0.5516`.
- **Human PK Gaps:** Because Solvay Duphar discontinued clinical development prior to commercialization, **quantitative human oral bioavailability (`%F`), first-pass hepatic extraction, unbound fraction (`fu`), and absolute plasma `Cmax` are unpublished**.
- **Clinical PD Proxy (`PMID:7756102`):** In a double-blind, 6-way crossover study in 19 healthy male volunteers, single oral doses of **3 mg and 10 mg** elopiprazole (`DU 29894`) produced clear central exposure over 24 h (with secondary literature noting a long elimination half-life ≥30–40 h). Oral bioavailability is sufficient for central D2/5-HT1A occupancy at 3–10 mg, but unbound plasma `Cmax` cannot be verified against unmeasured `EPHX2` potency.

---

### 4. Clinical Safety, Commercial Status & Regimen Fit
- **Observed Human Neuroendocrine Toxicity (`PMID:7756102`):** At single oral doses of 3 mg and 10 mg in healthy volunteers, elopiprazole caused statistically significant **hyperprolactinemia** (3 mg comparable to 3 mg haloperidol; 10 mg significantly greater than haloperidol), significant **ACTH, cortisol, and growth hormone elevation** (10 mg), and **body temperature reduction / blunted diurnal thermoregulation**.
- **Missing Safety Package:** No published hERG/QTc, DILI, carcinogenicity, or chronic human toxicology data exist (`withdrawn_flag: false`, `black_box_warning: 0` solely reflect unapproved status). Chronic D2 blockade carries severe risks of extrapyramidal symptoms, tardive dyskinesia, metabolic/endocrine disruption, and alpha-1–mediated orthostatic hypotension.
- **Commercial Availability:** `CAS 115464-77-2` is **not** an approved prescription drug or OTC/nutraceutical compound; it is available solely as a non-clinical research chemical.
- **Regimen Conclusion:** `REJECTED_CLINICAL_SAFETY`. Neither `CHRONIC_DAILY_CANDIDATE` (required for sustained sEH/EET modulation) nor `INTERMITTENT_PULSE_ONLY` is viable given sub-nanomolar D2 antagonism (`Ki = 0.42 nM`), acute human neuroendocrine perturbation at 3–10 mg, discontinued development, and absence of chronic human safety or PK data.