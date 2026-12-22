# Primary Scientific Audit: Sarizotan (`CHEMBL220808`) vs. MAO-B (`CHEMBL2039` / `P27338`)

## 1. Executive Summary & Regimen Classification
- **Verdict:** `REJECTED_CLINICAL_SAFETY`
- **Regimen Fit Classification:** `REJECTED_CLINICAL_SAFETY` *(disqualified from both `CHRONIC_DAILY_CANDIDATE` and `INTERMITTENT_PULSE_ONLY` aging regimens)*
- **Core Rationale:** Although sarizotan (`CHEMBL220808`) yields a favorable consensus docking score against Monoamine oxidase B (MAO-B, `CHEMBL2039`, UniProt `P27338`; `-11.56 kcal/mol`, `conf1 = -11.2 kcal/mol`, `conf2 = -11.92 kcal/mol`; 14 contacts including 4 polar contacts across `CYS172_A`, `GLN206_A`, `ILE198_A`, `ILE199_A`, `ILE316_A`, `LEU164_A`, `LEU171_A`, `PHE168_A`, `PHE343_A`, `PRO104_A`) with low structural similarity to known MAO-B actives (`max_tanimoto = 0.2424`), it has **zero verified MAO-B enzymatic inhibition** in PubMed or ChEMBL, carries **single-digit nanomolar off-target agonism/antagonism across 5-HT1A and D2-like receptors**, and poses a **potent hERG (`I_Kr`) cardiotoxicity liability (`IC50 = 183 nM`, `PMID:31362019`)** alongside failed/terminated Phase 3 clinical development.

---

## 2. Target Novelty & Pharmacology (MAO-B vs. Verified ChEMBL Profile)
- **PubMed Novelty (`pubmed_novelty = 0`):** No published biochemical, cellular, or in vivo evidence links sarizotan to direct inhibition of MAO-B (`CHEMBL2039`, UniProt `P27338`). Existing Parkinson's disease literature evaluates sarizotan strictly as an adjunctive serotonergic/dopaminergic anti-dyskinetic agent (`PMID:40808408`) or preclinical 5-HT1A modulator (`PMID:42966410`), not an MAO-B inhibitor.
- **ChEMBL Bioactivity & Off-Target Promiscuity (9 `nM` records on `CHEMBL220808`):**
  - `CHEMBL273` (5-HT1A receptor): `Ki = 2.239 nM` (`pChEMBL = 8.65`)
  - `CHEMBL214` (5-HT1A receptor): `IC50 < 6.0 nM`; `EC50 = 77.62 nM` (`pChEMBL = 7.11`)
  - `CHEMBL1899` (5-HT3A receptor): `IC50 < 6.0 nM`
  - `CHEMBL339` / `CHEMBL217` (D2 dopamine receptor): `Ki = 19.05 nM` (`pChEMBL = 7.72`), `IC50 < 6.0 nM`
  - `CHEMBL234` (D3 dopamine receptor): `IC50 < 6.0 nM`
  - `CHEMBL219` (D4 dopamine receptor): `IC50 < 6.0 nM`
  - `CHEMBL322` (5-HT2A receptor): `Ki = 2137.96 nM` (`pChEMBL = 5.67`)
- **Selectivity Risk:** Any putative micromolar or sub-micromolar MAO-B engagement would be completely overwhelmed in vivo by potent CNS monoamine receptor activity (`2.2–19 nM`), creating unacceptable neuropsychiatric, autonomic, and serotonergic/dopaminergic adverse event risk in healthy aging populations.

---

## 3. Human Pharmacokinetics, Oral Bioavailability & Exposure Margin
- **Physicochemical Profile (PubChem `CID:6918388`):** `MW = 348.4 g/mol`, `XLogP = 4.1`, `RotatableBondCount = 5`, `QED = 0.7433`.
- **Human Oral PK (`PMID:17542349`, `PMID:17654694`):**
  - Evaluated orally as sarizotan HCl in Phase 1 single-dose (`0.5–25 mg`) and repeat-dose (`5–20 mg b.i.d.`) studies, as well as Phase 2/3 trials (`1 mg b.i.d.` in PD PADDY-1/2; `2–10 mg b.i.d.` in Rett syndrome STARS).
  - Rapid oral absorption (`tmax = 0.5–2.25 h`), dose-proportional `Cmax` and `AUC` from `0.5–25 mg`, terminal `t1/2 = 5–7 h`, steady state within `24 h`, and non-saturable hepatic/metabolic clearance yielding three minor circulating metabolites below parent AUC (`PMID:17542349`). No PK interaction with levodopa (`100 mg t.i.d.`) was observed at `5 mg b.i.d.` (`PMID:17654694`).
  - **Data Gap & Unbound Exposure:** Absolute human oral bioavailability (`%F`) and exact numeric human `Cmax` (`ng/mL`) are not reported in public Phase 1 abstracts (`PMID:17542349`), and sarizotan exhibits very high plasma protein binding (`~99.8%`, `fu ~0.002`). Thus, free plasma `Cmax` at clinical doses is strictly bounded in the low-nanomolar range—already sufficient to saturate 5-HT1A/D2-like receptors (`< 6–19 nM`), while leaving no safe therapeutic window above hERG inhibition.

---

## 4. Clinical Safety, Cardiotoxicity & Regulatory / Commercial Status
- **Potent hERG Blockade & QT_c Risk (`PMID:31362019`):** Whole-cell patch-clamp recordings at 37 °C in hERG-expressing HEK293 cells demonstrated potent `I_hERG` inhibition (`IC50 = 183 nM`) and native guinea-pig ventricular `I_Kr` blockade. Sarizotan significantly prolonged ventricular action potential duration (`APD90` by `+14.1 ± 3.3%` at `100 nM` and `+29.8 ± 3.1%` at `1 µM`) and induced action potential triangulation at concentrations relevant to human therapeutic dosing—an unacceptable pro-arrhythmic (`QT_c` prolongation / Torsades de Pointes) hazard for older adults.
- **Clinical Trial Failures (`clinical_trials_count = 5`):**
  - **Parkinson's Dyskinesia:** Phase 3 `NCT00105521` and `NCT00105508` (completed; failed primary antidyskinetic endpoints vs. placebo), Phase 2 `NCT00314288` (completed).
  - **Tardive Dyskinesia:** `NCT00310661` (terminated).
  - **Rett Syndrome (STARS):** Phase 2/3 `NCT02790034` (terminated after failing primary respiratory endpoints).
- **CAS & Commercial / OTC Availability:** CAS `351862-32-3` (`EMD 128130`). Sarizotan is **never FDA/EMA-approved**, **not available OTC**, and carries ChEMBL `max_phase = 3` (`oral: False` clinical-candidate flag). It is sold strictly as a **for-research-use-only** laboratory chemical (e.g., Sigma-Aldrich, MedChemExpress).

---

## 5. Final Recommendation
**Reject (`REJECTED_CLINICAL_SAFETY`).** Do not advance `maob_CHEMBL220808` to MD simulation or aging validation. Despite favorable in silico MAO-B docking (`-11.56 kcal/mol`), sarizotan is a discontinued Phase 3 CNS drug with potent hERG cardiotoxicity (`IC50 = 183 nM`, `PMID:31362019`), overwhelming `2.2–19 nM` 5-HT1A/5-HT3A/D2/D3/D4 off-target pharmacology, no proven MAO-B activity, and no approved or OTC human formulation.