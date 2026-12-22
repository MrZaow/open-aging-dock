# Primary Scientific Audit: CY208-243 (`rock2_BROAD_01283`) vs. ROCK2 (`CHEMBL2973`)

**Audit Verdict:** `REJECTED_CLINICAL_SAFETY`  
**Regimen Fit Classification:** `REJECTED_CLINICAL_SAFETY` *(unsuitable for either `CHRONIC_DAILY_CANDIDATE` or `INTERMITTENT_PULSE_ONLY` aging regimens)*

---

## 1. Compound Identity, CAS & Commercial Availability
* **Name / Identifiers:** CY208-243 (`CY 208-243`, `CY-208,243`, `BROAD_01283`)
* **CAS Registry Number:** `100999-26-6` (verified via PubChem)
* **PubChem CID:** `58144` (MW `274.4`, `XLogP = 3.5`, `RotatableBondCount = 0`)
* **ChEMBL Match:** `CHEMBL313737` (exact SMILES match: `CN1Cc2ccccc2[C@@H]2c3cccc4[nH]cc(c34)C[C@H]21`; stereoisomer record `CHEMBL105117` also exists)
* **Clinical / Commercial / OTC Status:** Discontinued Phase 2 investigational small molecule originally developed by Sandoz (now Novartis). It has **0** active/registered trials on ClinicalTrials.gov, is **not** approved by FDA/EMA, is **not** commercially available as a prescription drug or OTC supplement, and is restricted to research chemical supply.

---

## 2. Target Validation & PubMed Novelty vs. ROCK2 (`CHEMBL2973`)
* **Aging Target:** Rho-associated protein kinase 2 (**ROCK2**, `CHEMBL2973`, UniProt `O75116`).
* **In Silico Docking Profile:** Consensus `-10.131 kcal/mol` (`conf1 = -10.112 kcal/mol`, `conf2 = -10.15 kcal/mol`), `12` contacts (`1` polar) across `ILE98_A, ALA119_A, MET169_A, GLU170_A, TYR171_A, MET172_A, LEU221_A, ALA231_A, ASP232_A, PHE384_A`; `max_tanimoto = 0.1818` vs. known ROCK2 ligands; `QED = 0.6625`. Molecular dynamics validation has **not** been performed (`md_verdict = null`).
* **Novelty & Biochemical Evidence:** PubMed queries for CY208-243 combined with `ROCK2`, `Rho kinase`, `aging`, or `senescence` return **0 hits** (`pubmed_novelty = []`). ChEMBL contains **0 bioactivity measurements** for `CHEMBL313737` or `CHEMBL105117` against `CHEMBL2973` (`O75116`). Thus, predicted ROCK2 binding is purely computational and unconfirmed biochemically.

---

## 3. ChEMBL Pharmacology & Off-Target Liability
CY208-243 is a centrally active, selective **dopamine D1 receptor partial agonist** with sub-micromolar primary activity and multiple off-targets in ChEMBL (`CHEMBL313737`, `CHEMBL105117`):
* **Primary Target — Dopamine D1A (`CHEMBL265`):** `pD2 = 6.1` (`doc: CHEMBL1127850`, `~794 nM`; also `pD2 = 6.1–6.9`, `~126–794 nM` in `doc: CHEMBL1126644`), while inactive at D2 (`CHEMBL339`, Control `0.0%`, `doc: CHEMBL1125735`). Literature also notes functional selectivity at prefrontal D1 receptors (`PMID:30532019`, `PMID:35784852`).
* **CYP1A2 (`CHEMBL3356`):** Potent qHTS hit with `AC50 = 316.23 nM` (`pChEMBL = 6.50`, `doc: CHEMBL1201862`), creating drug-drug interaction liability.
* **CYP3A4 (`CHEMBL340`):** `AC50 = 5011.87 nM` (`pChEMBL = 5.30`, `~5.0 uM`, `doc: CHEMBL1201862`).
* **Additional qHTS Off-Targets (`doc: CHEMBL1201862`):** `CHEMBL1795091` (RGS4, potency `843.7 nM`), `CHEMBL1075138` (TDP1, potency `2660.9–15848.9 nM`), `CHEMBL2903` (ALOX15, `3162.3 nM`, `pChEMBL = 5.50`), and `CHEMBL1293224` (MAPT/Tau, `7943.3–12589.3 nM`, `pChEMBL = 4.90–5.10`). Inactive (`IC50 > 20 uM`) on SARS-CoV-2 (`CHEMBL4303835`) and HDAC6 (`CHEMBL1865`).

---

## 4. Human Pharmacokinetics, Oral Bioavailability & Exposure vs. Affinity
* **Oral Bioavailability (`%F`) & PK Gaps:** Oral systemic activity in humans is demonstrated by clinical motor/cardiovascular responses after oral doses of `5–40 mg` (`PMID:2725884`, `PMID:2571082`), consistent with `MW 274.4`, `XLogP 3.5`, and `0` rotatable bonds. However, quantitative human `%F`, first-pass hepatic extraction, plasma protein binding (`fu`), half-life, and unbound plasma `Cmax` are **not published** in PubMed or ClinicalTrials.gov.
* **Exposure vs. Predicted Affinity:** Because human unbound `Cmax` is unreported and ROCK2 `IC50`/`Ki` is unmeasured (`md_verdict = null`), an on-target ROCK2 therapeutic index cannot be established. Critically, human doses (`5–40 mg`) already achieve CNS-active D1 receptor engagement (`~126–794 nM`) and approach the CYP1A2 `AC50` (`316.23 nM`), meaning off-target dopaminergic and metabolic liabilities precede any unverified ROCK2 modulation.

---

## 5. Clinical Safety & Toxicity Assessment
Peer-reviewed human clinical studies directly document dose-limiting toxicity and safety termination:
1. **Premature Safety Discontinuation:** In a Phase 2 study of `23` de novo Parkinson's disease patients (`PMID:1535688`), CY208-243 monotherapy/combination **"was prematurely discontinued for safety reasons."**
2. **Dose-Limiting Toxicity Above 40 mg:** In a double-blind, placebo-controlled rising single-dose study (`5–40 mg`, `n = 6`, `PMID:2725884`), efficacy was low and **"toxicity data precluded further increases in dosage."**
3. **Autonomic & Cardiovascular Toxicity:** In never-treated parkinsonian patients (`PMID:2320249`), CY208-243 significantly reduced supine blood pressure, heart rate, and plasma norepinephrine, **eliciting orthostatic hypotension** and blunting the sympathetic norepinephrine rise on standing.
4. **CNS Adverse Effects & Tolerance:** Single `40 mg` doses induced dyskinesias in Parkinson's patients (`PMID:2571082`), and even pulsatile administration caused rapid behavioral tolerance in MPTP-treated primates (`PMID:8615134`).
5. **Preclinical Safety Gaps:** No published human hERG, DILI, or carcinogenicity datasets exist due to early clinical discontinuation.

---

## 6. Conclusion
Although CY208-243 (`CAS 100999-26-6`, `CHEMBL313737`) has no prior literature linking it to ROCK2 (`CHEMBL2973`, UniProt `O75116`) or aging, it is **rejected for clinical safety** (`REJECTED_CLINICAL_SAFETY`): Phase 2 human trials were prematurely halted for safety reasons (`PMID:1535688`), dose escalation above `40 mg` was blocked by toxicity (`PMID:2725884`), and human exposure causes orthostatic hypotension (`PMID:2320249`), dyskinesias (`PMID:2571082`), potent D1 agonism (`pD2 = 6.1–6.9`), and sub-micromolar CYP1A2 inhibition (`AC50 = 316.23 nM`).