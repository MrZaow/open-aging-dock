# Primary Audit Dossier: AZD-5423 (`CHEMBL4072756`) vs. ROCK2 (`CHEMBL2973`)

**Audit Verdict:** `REJECTED_CLINICAL_SAFETY`  
**Regimen Classification:** `REJECTED_CLINICAL_SAFETY` (Disqualified for both `CHRONIC_DAILY_CANDIDATE` and `INTERMITTENT_PULSE_ONLY`)

---

## 1. Compound Identity & Commercial Availability
- **Compound:** AZD-5423 (AZD5423; `CHEMBL4072756`; PubChem CID `24825740`; CAS `1034148-04-3`)
- **Structure & Physicochemistry:** SMILES `COc1cccc([C@@H](Oc2ccc3c(cnn3-c3ccc(F)cc3)c2)[C@H](C)NC(=O)C(F)(F)F)c1`; MW `487.4 g/mol`; `XLogP = 5.7`; `7` rotatable bonds; `QED = 0.3567`; aqueous solubility `12,000 nM` (`12 µM`, `CHEMBL2362975`).
- **Clinical & Commercial Status:** Discontinued AstraZeneca Phase 2 investigational inhaled selective glucocorticoid receptor modulator (SGRM) evaluated in 5 completed trials (`NCT01310322`, `NCT01635985`, `NCT01225549`, `NCT01555099`, `NCT01037504`). Not FDA/EMA-approved and not available OTC; sold exclusively as a laboratory research chemical.

---

## 2. Novelty & Target Engagement Assessment (`ROCK2`, `CHEMBL2973`)
- **PubMed Novelty:** `0` publications link AZD-5423 to Rho-associated protein kinase 2 (`ROCK2`, `CHEMBL2973`) inhibition or ROCK2-mediated aging/longevity pathways.
- **In Silico Docking & Structural Evidence:** Consensus docking score `-9.98 kcal/mol` (`conf1: -9.836 kcal/mol`; `conf2: -10.124 kcal/mol`) with `15` contacts and `2` polar interactions (`ALA102_A`, `ALA119_A`, `ALA231_A`, `ARG100_A`, `ASP232_A`, `GLY101_A`, `ILE98_A`, `LEU221_A`, `LYS121_A`, `MET169_A`). Low structural similarity to known ROCK2 ligands (`max_tanimoto = 0.2258`) and no MD validation (`md_verdict: null`).
- **Biochemical Validation:** `0` ChEMBL ROCK2 activity records exist for `CHEMBL4072756`. While `PMID:36166972` reported kinase off-target binding of AZD-5423 to RIPK3 (docking to Lys50/Arg313), direct ROCK2 enzymatic inhibition remains entirely unverified.

---

## 3. ChEMBL Pharmacology & Off-Target Liability
AZD-5423 is an ultra-potent **Glucocorticoid Receptor (GR) agonist/SGRM**, creating a severe, inverted selectivity barrier against ROCK2 repurposing:
- **Primary Target (`GR`):**
  - `CHEMBL2034` (Glucocorticoid receptor): `IC50 = 0.049 nM` (`pChEMBL = 10.31`), `0.16 nM` (`9.80`), `0.9 nM` (`9.05`)
  - `CHEMBL3368` (Glucocorticoid receptor): `IC50 = 0.14 nM` (`pChEMBL = 9.85`)
- **Other Nuclear Receptors:** Progesterone receptor (`CHEMBL208`) `IC50 = 1760 nM` (`pChEMBL = 5.75`); Mineralocorticoid receptor (`CHEMBL1994`) `IC50 > 5000 nM`; Androgen (`CHEMBL3072`), ERα (`CHEMBL206`), ERβ (`CHEMBL242`) `IC50 > 10000 nM`.
- **Published Kinase Off-Target:** RIPK3 inhibition (`PMID:36166972`).

---

## 4. Human Oral Bioavailability (%F), PK & Exposure vs. Affinity
- **Soft-Drug / Inhaled Design:** AZD-5423 was deliberately engineered as an inhaled "soft drug" with rapid systemic clearance and low aqueous solubility (`12 µM`) to limit systemic exposure (`PMID:28937774`, `PMID:28281196`).
- **Oral Bioavailability & Human Cmax:** In clinical PK evaluations (`PMID:28281196`, `NCT01310322`, `NCT01635985`), oral bioavailability is only **~2.3%–3.4%** due to poor solubility and first-pass metabolism; a `1200 µg` oral suspension yielded a total plasma `Cmax` of **`0.841 nmol/L` (`0.841 nM`)** (vs. rat `Cmax = 122 nM` in `CHEMBL376`). Even via inhalation (`300 µg` lung-deposited dose), pulmonary bioavailability is `27%–49%` with fast lung absorption (`t1/2 = 0.59–0.78 h`, `PMID:28281196`).
- **Exposure–Affinity Mismatch:** Given `XLogP = 5.7` and high plasma protein binding, human **unbound plasma `Cmax` is sub-0.1 nM**, far below any plausible ROCK2 `IC50`/`Ki`, whereas `GR` is already saturated at `0.049–0.16 nM`.

---

## 5. Clinical Safety & Discontinuation Summary
- **Endocrine / HPA-Axis Toxicity:** In the 12-week Phase 2 COPD trial (`NCT01555099`, `n=353`, `PMID:28212463`), inhaled AZD-5423 significantly suppressed **24-hour plasma cortisol** (HPA-axis suppression) while failing to improve pre-bronchodilator FEV1 or inflammatory markers. Preclinical rat studies also documented **thymic involution** (`PMID:28937774`).
- **Conclusion:** Because sub-nanomolar GR activation (`IC50 = 0.049 nM`) triggers HPA-axis/cortisol suppression and immunosuppression well below any systemic concentration capable of inhibiting ROCK2, and oral bioavailability is ~2.3–3.4% (`Cmax = 0.841 nM`), AZD-5423 is **rejected on clinical safety and PK/PD grounds** (`REJECTED_CLINICAL_SAFETY`).

---

## Key Verified Citations
- `CHEMBL4072756`, `CHEMBL2973`, `CHEMBL2034`, `CHEMBL3368`, `CHEMBL208`, `CHEMBL1994`, `CHEMBL3072`, `CHEMBL206`, `CHEMBL242`, `CHEMBL2362975`, `CHEMBL376`
- `PMID:28281196` (Human PK, oral/inhaled bioavailability, `0.841 nmol/L` oral Cmax)
- `PMID:28212463` (Phase 2 COPD `NCT01555099`, 24-hr cortisol suppression & lack of efficacy)
- `PMID:28937774` (Soft-drug inhaled SGRM design, thymic involution)
- `PMID:32982485`, `PMID:23865465`, `PMID:36166972` (SGRM review, crystal forms, RIPK3 activity)
- `NCT01310322`, `NCT01635985`, `NCT01225549`, `NCT01555099`, `NCT01037504`; PubChem CID `24825740`; CAS `1034148-04-3`.