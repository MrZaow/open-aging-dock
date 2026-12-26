<!-- task_key=pk_cmax_audit:ephx2_CHEMBL595573 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=@MrZaow (gemini-flash) -->

# Clinical Pharmacokinetics & Target-Engagement Audit: MK-0557 (`CHEMBL595573`) for Soluble Epoxide Hydrolase (`EPHX2` / sEH)

## 1. Candidate & Pharmacology Summary
- **Compound:** MK-0557 (`CHEMBL595573`, PubChem `CID 11491176`, CAS `328232-95-7` / `935765-76-7`; MW `406.4` Da, XLogP `2.6`, 3 rotatable bonds).
- **Primary Mechanism (ChEMBL):** Potent, selective oral **NPY5R antagonist** (`CHEMBL4561` IC50 = `1.259–1.3` nM, Ki = `1.6` nM, pChEMBL `8.80–8.90`; `CHEMBL2548` IC50 = `2.1` nM). Weak secondary affinity at D3 dopamine receptor (`CHEMBL234` Ki = `3,566.15` nM, pChEMBL `5.45`).
- **Target Audit (`EPHX2` / sEH):** Consensus docking `-11.203 kcal/mol` (`md_verdict`: `MARGINAL_BINDER`). **Zero** experimental EPHX2/sEH bioactivity records exist in ChEMBL (`chembl_total_nM_records = 5`, none for EPHX2) or PubMed.

## 2. Human Dosing, Bioavailability (`%F`), `Cmax`, and BBB Penetration
- **Regulatory Status:** Investigational Merck & Co. asset discontinued after Phase 3 obesity failure; **no FDA/EMA approval or prescribing label** exists.
- **Clinical Oral Dosing Regimens:**
  - **Obesity Phase 2/3:** Dose-ranging evaluated `0.2–25 mg/day` PO; **`1 mg/day` PO QD** was selected as the optimal Phase 3 dose (`PMID:17011500`, `PMID:17426325`, `PMID:17712121`).
  - **Schizophrenia Cognitive Impairment Phase 2:** **`10 mg/day` PO QD** tablet for 15 weeks (`NCT00482430`).
- **Human PK Parameters (`%F`, `Cmax`, `fu`, `t1/2`):**
  - Quantitative human `%F`, total/unbound plasma `Cmax` (nM/µM), plasma protein binding (`fu`), and terminal `t1/2` are **not publicly disclosed** in open PubMed abstracts, FDA/EMA labels, or ClinicalTrials.gov (`hasResults = False` across all 5 trials).
- **BBB Penetration & Exposure Inference via PET:**
  - Using the NPY5R PET tracer `[11C]MK-0233` (`PMID:17011500`, `PMID:21437342`), oral MK-0557 crossed the human BBB and achieved **>90% (~98% at `1.25 mg`) central NPY5R occupancy at 24 h post-dose**.
  - Anchored to NPY5R `Ki = 1.6 nM`, >=90–98% trough brain occupancy at `1–1.25 mg/day` indicates sustained unbound CNS/plasma trough concentrations (`Cmin,u`) in the **low-to-mid nanomolar range (~10–80 nM)**, and ~10-fold higher at `10 mg/day` (`NCT00482430`), assuming linear PK (exact `Cmax,u` unverified).

## 3. Unbound `Cmax` vs. EPHX2 Potency & Off-Target Risk
- Because MK-0557 (`MARGINAL_BINDER` on MD) lacks any validated EPHX2 IC50/Ki, any off-target sEH inhibition—if present at all—would plausibly require micromolar concentrations (`>=1–10 µM`).
- At the standard `1 mg/day` clinical dose, inferred unbound human exposure (tens of nanomolar) is **orders of magnitude too low** to engage a marginal micromolar off-target. Escalating well above `10–25 mg/day` to chase micromolar exposure is unvalidated for human safety and encroaches on D3R (`Ki = 3.57 µM`) and recently predicted computational off-targets (e.g., IRAK4/SLC15A1 in `PMID:42793211`, `PMID:42946394`).

## 4. ClinicalTrials.gov Aging / Metabolic Context
All 5 completed Merck trials (`NCT00092859` n=1500, `NCT00092872` n=359, `NCT00533481` n=497, `NCT00533598`, `NCT00482430` n=50) evaluated obesity (adult BMI 30–43 kg/m2, ages 18–65 in `PMID:17426325`) or schizophrenia cognition. None targeted aging endpoints, older-adult cohorts, or EPHX2/vascular biology. MK-0557 `1 mg/day` was well tolerated over 24–52 weeks (`PMID:17712121`), failing solely on insufficient weight-loss efficacy (`PMID:17011500`, `PMID:17426325`).

## 5. Verdict: `PK_LOW_EXPOSURE`
Public human PK metrics (`%F`, `Cmax`, `fu`, `t1/2`) are undisclosed, and the `1 mg/day` oral regimen (`10 mg/day` in schizophrenia) is calibrated for `1.3–1.6 nM` NPY5R occupancy—yielding inferred low-to-mid nanomolar unbound exposure that is insufficient for an unvalidated `MARGINAL_BINDER` on `EPHX2`.