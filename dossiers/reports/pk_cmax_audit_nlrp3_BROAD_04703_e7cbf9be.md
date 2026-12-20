<!-- task_key=pk_cmax_audit:nlrp3_BROAD_04703 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

### Dose & Oral Bioavailability (%F)
Xaliproden (`CHEMBL1512580`, `SR57746A`; MW `381.44 g/mol`, `max_phase = 3.0`, `oral = False` in ChEMBL, `black_box_warning = 0`, `withdrawn_flag = False`) is a discontinued oral **5-HT1A receptor agonist** (`h5-HT1A pKi = 9.00` -> **`Ki = 1.0 nM`**; `PMID:19508400` / `PMC2795245`) with **no US FDA label** (OpenFDA 404). Across Phase 2/3 trials in ALS, Alzheimer's disease (AD), and oxaliplatin neuropathy, clinical oral dosing was **1 mg or 2 mg once daily** (`PMID:15204012`, `PMID:15204011`). Quantitative human oral bioavailability (`%F`) is not published in EuropePMC, PubMed, or ChEMBL.

### Plasma Cmax & Unbound Fraction vs Target Exposure
No quantitative human `Cmax` (`ng/mL`/`nM`), `t1/2`, or `%` plasma protein binding (`fu`) data exist in retrieved API sources. With a **`1–2 mg/day`** oral dose (`2.6–5.2 umol/day`) and high lipophilicity (**`ALogP = 6.19`**, `1` Ro5 violation), extensive protein/lipid sequestration (`fu << 1%`) restricts **unbound systemic and tissue `Cmax` to low- or sub-nanomolar concentrations**. While this suffices for `1.0 nM` `5-HT1A` activation, it cannot drive micromolar off-target NLRP3 inflammasome inhibition. ChEMBL records **zero NLRP3 bioactivity** (only `17.8–20 uM` USP1/APEX1 and `117.1 uM` BSEP `IC50`s), and the candidate lacks MD verification (`-10.128 kcal/mol` docking, `md_verdict = null`); `PMID:27110092` only reported downstream `5-HT1A`-mediated suppression of TNF-alpha-induced IL-1beta/IL-6 mRNA in ARPE-19 cells rather than direct NLRP3 binding.

### BBB Penetration & Tissue Distribution
Low polar surface area (`PSA = 3.24 A^2`, `HBD = 0`) enables brain access (`mouse 5-HT1A ID50 = 3.3–3.5 mg/kg PO`; `PMID:19508400`), though human CSF levels are unreported and free brain concentration at `1–2 mg/day` remains constrained by `ALogP = 6.19`.

### ClinicalTrials.gov & Safety Cross-Check
ClinicalTrials.gov lists **5 Phase 3 trials**: **2** completed 18-month AD studies (`NCT00104013`, `NCT00103649`) and 3 CIPN trials (`NCT00272051`, `NCT00305188`, `NCT00603577` terminated). Xaliproden **failed primary endpoints** in Phase 3 ALS (`n = 2,077` combined; `PMID:15204012`) and AD (`n = 2,761` combined, `33–46%` 18-month discontinuation; `PMID:19300882` / `PMC12877523`), resulting in **program discontinuation** (`PMID:19814656`) with dose-dependent serotonergic AEs (`PMID:15204012`).

### Final PK Verdict
**`PK_LOW_EXPOSURE`**: Clinical dosing of only `1–2 mg/day` PO with `ALogP = 6.19`, missing quantitative human `Cmax`/`%F`/`fu`, potent `1.0 nM` 5-HT1A off-target engagement, unvalidated NLRP3 (`md_verdict = null`), and Phase 3 discontinuation fail to support NLRP3 target reachability.