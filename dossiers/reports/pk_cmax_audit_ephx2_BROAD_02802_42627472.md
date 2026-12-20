<!-- task_key=pk_cmax_audit:ephx2_BROAD_02802 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

### Dose & Oral Bioavailability (%F)
MK-0557 (`CHEMBL4591460`; MW `406.42 g/mol`, `max_phase = None` in ChEMBL despite Phase 3 CT.gov status, `oral = False`, `black_box_warning = 0`, `withdrawn_flag = False`) is an investigational, orally active, selective **neuropeptide Y Y5 receptor (`NPY5R`) antagonist** developed by Merck for obesity (`PMID:17011500`, `PMID:17426325`) with **no FDA label** (OpenFDA 404). Based on a multiple-dose human **PET brain-occupancy study** and a 12-week dose-ranging study (`PMID:17011500`), the optimal Phase 2/3 clinical dose was **1 mg orally once daily** (`NCT00092859`, `NCT00092872`, `PMID:17011500`, `PMID:17426325`, `PMID:17712121`). Quantitative human oral `%F` is not published in EuropePMC, PubMed, or ChEMBL.

### Plasma Cmax & Unbound Fraction vs Target Exposure
No quantitative human `Cmax` (`ng/mL`/`nM`), `t1/2`, or `%` plasma protein binding (`fu`) values are disclosed in retrieved EuropePMC/PubMed records or ChEMBL. However, at a micro-regimen of **`1 mg/day`** (`2.46 umol` daily oral dose, `MW = 406.42`), systemic plasma concentrations are constrained to low nanomolar levels sufficient only for high-affinity NPY5R engagement, far below sub-micromolar or micromolar unbound thresholds required for unvalidated off-target EPHX2 inhibition (`-11.51 kcal/mol` docking, `STABLE_BINDER`, `1.045 A` RMSD). ChEMBL lists only 3 inactive screening records (`0.16–7.09%` inhibition at 10–20 uM in SARS-CoV-2) and **zero EPHX2 bioactivity**.

### BBB Penetration & Tissue Distribution
With `MW = 406.42 Da`, `ALogP = 3.60`, and `PSA = 86.11 A^2` (`0` Ro5 violations, `QED = 0.67`), MK-0557 crosses the human BBB as directly demonstrated by human **brain NPY5R PET receptor occupancy** at `1 mg/day` (`PMID:17011500`), though quantitative CSF concentrations are unpublished.

### ClinicalTrials.gov & Safety Cross-Check
ClinicalTrials.gov lists **5 completed trials**: four Phase 2/3 obesity trials (`NCT00092859` 2-yr Phase 3, `NCT00092872` 1-yr Phase 3, `NCT00533598`, `NCT00533481`) and **1** cognitive/CNS trial (`NCT00482430`, Phase 2 cognitive impairment in schizophrenia). Across 52-week RCTs (`N = 1,661` in `PMID:17011500`; `N = 359` in `PMID:17426325`; `N = 497` in `PMID:17712121`), `1 mg/day` MK-0557 was well tolerated without serious drug-related adverse events, **but failed to achieve clinically meaningful weight loss** (`1.6 kg` vs placebo in `PMID:17426325`; no additive effect with sibutramine/orlistat in `PMID:17712121`) and was discontinued.

### Final PK Verdict
**`PK_LOW_EXPOSURE`**: Although `1 mg/day` MK-0557 crosses the BBB and engages central NPY5R with benign 52-week tolerability, the low `1 mg/day` clinical dose, unpublished quantitative human `Cmax`/`%F`/`fu`, discontinued status, and lack of EPHX2 bioactivity preclude reliable systemic/CNS EPHX2 engagement.