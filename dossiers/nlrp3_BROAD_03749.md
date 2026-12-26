## Tier 1 Primary Audit: Rilpivirine (`BROAD_03749`) → NLRP3 (`CHEMBL1741208` / UniProt `Q96P20`)

**Final Verdict:** `REJECTED_CLINICAL_SAFETY`  
**Regimen & Safety Classification:** `REJECTED_CLINICAL_SAFETY`

---

### 1. Candidate & Target Identity
* **Compound:** Rilpivirine (`BROAD_03749`, `CHEMBL175691`, PubChem `CID:6451164`, MW `366.4 g/mol`, XLogP `4.5`)
* **CAS Numbers:** Free base `500287-72-9`; Hydrochloride salt `700361-47-3`
* **Target:** NACHT, LRR and PYD domains-containing protein 3 / NLRP3 (`CHEMBL1741208`, UniProt `Q96P20`)
* **In Silico Docking & MD Summary:** Consensus score `-9.317 kcal/mol` (`conf1 = -9.466`, `conf2 = -9.168 kcal/mol`), `max_tanimoto = 0.2317`, `QED = 0.6175`; 13 contacts (3 polar) across `ALA228_A, ARG578_A, ASP662_A, GLN624_A, GLU629_A, ILE411_A, LEU628_A, PRO352_A, SER626_A, THR439_A`; MD verdict `STABLE_BINDER` (`RMSD = 1.102 Å`, interaction energy `-41.65 kcal/mol`).

---

### 2. PubMed Novelty & ChEMBL Pharmacology
* **Already Published on NLRP3 Pathway (Not Novel):** `PMID:37738799` (*Biomed Pharmacother*, Nov 2023) demonstrated that rilpivirine inhibits the **NLRP3 inflammasome pathway** in vitro in human hepatic cells (reducing NLRP3 protein expression, caspase-1 activation, and *IL-1β* transcription), suppresses NF-κB/MAPK (p38/JNK) inflammatory signaling in murine NAFLD, and exerts anti-inflammatory activity ex vivo in PBMCs from chronic liver disease patients. While `PMID:37738799` did not establish direct NACHT-domain binding vs. upstream transcriptional suppression, NLRP3 inflammasome inhibition by rilpivirine is already documented. (`PMID:33542150` relates to CARD8 sensing of HIV-1 protease rather than direct rilpivirine-NLRP3 inhibition.)
* **Primary Pharmacology (`CHEMBL175691`):** FDA-approved (`max_phase = 4.0`) oral non-nucleoside reverse transcriptase inhibitor (NNRTI) targeting HIV-1 reverse transcriptase (`CHEMBL247`), with potent antiviral `EC50 = 0.5–7.95 nM` (`CHEMBL378`). ClinicalTrials.gov entries (`NCT01736761`, `NCT05660980`, `NCT02397096`, `NCT05112939`, `NCT06411223`) are exclusively HIV-1 antiretroviral trials.

---

### 3. Oral Bioavailability, Delivery & Clinical PK vs. Predicted Affinity
* **Oral Absorption & First-Pass Metabolism:** Absolute oral bioavailability (`%F`) is **unknown** (no IV formulation exists). Rilpivirine exhibits poor aqueous solubility and strict pH-dependent absorption: it must be taken with a caloric meal (~533–928 kcal), as fasted administration reduces `AUC` and `Cmax` by **~40%**, and acid-suppressing drugs (PPIs) markedly impair exposure. Hepatic clearance occurs primarily via **CYP3A4** (ChEMBL `CHEMBL613694` liver microsome stability `73%`).
* **Human Steady-State `Cmax` vs. Predicted Affinity:** At the standard oral dose of **25 mg once daily** (Edurant), `Tmax` is `4–5 h`, mean steady-state total `Cmax` is **~220 ng/mL (`~600 nM`)**, `AUC24h` is `2,235–2,397 ng·h/mL`, and `Cmin` is `79–80 ng/mL`. However, plasma protein binding is **99.7%** (mainly albumin; unbound fraction $f_u \approx 0.003$).
* **Unbound Exposure Gap:** Unbound steady-state `Cmax` at 25 mg QD is only **~1.8 nM** (`~0.66 ng/mL`)—roughly **80-fold below** the ~150 nM affinity implied by `-9.317 kcal/mol` docking. Dose escalation or solubility-enhanced delivery to achieve ~150 nM unbound plasma levels would drive total systemic concentrations into the micromolar range.

---

### 4. Safety Liabilities & Regimen Fit
* **hERG Blockade & QTc Prolongation:** ChEMBL (`CHEMBL240`) documents potent **hERG `IC50 = 500 nM`** (plus `3,310 nM` in a separate assay). Clinically, FDA labeling reports concentration-dependent **QTc interval prolongation** at supratherapeutic doses (`75 mg` QD = 2.6× Cmax; `300 mg` QD = 6.7× Cmax). Because total `Cmax` at 25 mg QD (`~600 nM`) already approximates the 500 nM nominal hERG `IC50` (relying on 99.7% protein binding for margin), dose escalation or CYP3A4 inhibition creates unacceptable cardiac arrhythmia risk.
* **CNS / Psychiatric Warning:** FDA prescribing information carries a prominent warning for **Depressive Disorders** (severe depression, mood changes, suicidal ideation/attempt).
* **Hepatotoxicity & Cytotoxicity:** Classified as `vLess-DILI-concern` in FDA DILIrank; transient ALT/AST elevations occur in ~25% of chronic patients (`>5× ULN` in 1–4%). ChEMBL reports MT4 cell cytotoxicity `CC50 = 2,000 nM` (`CHEMBL388`) and ADMET `CC50 = 30,000 nM` (`CHEMBL612558`).
* **Antiretroviral Resistance & Access:** Strictly **prescription-only** (brand *Edurant* and generic 25 mg tablets; **no OTC availability**). Sub-therapeutic or off-label anti-aging exposure carries HIV NNRTI cross-resistance risk in undiagnosed carriers alongside major CYP3A4 drug-drug interactions.

### Conclusion
Although rilpivirine is a stable in silico binder (`-9.317 kcal/mol`) and has prior evidence of NLRP3 pathway suppression (`PMID:37738799`), it is **rejected (`REJECTED_CLINICAL_SAFETY`)** for geroprotective NLRP3 repurposing due to its ~1.8 nM unbound clinical `Cmax` (80-fold below predicted affinity), hERG `IC50 = 500 nM` with dose-limiting QTc prolongation, FDA depressive disorder/suicidality warnings, pH/food-dependent CYP3A4 PK, and prescription-only HIV antiretroviral status.