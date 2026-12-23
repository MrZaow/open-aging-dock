<!-- task_key=pk_cmax_audit:15pgdh_BROAD_03507 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

### Dose & Oral Bioavailability (%F)
PLX647 (`CHEMBL4224714`, `InChIKey: NODCQQSEMCESEC-UHFFFAOYSA-N`, MW `382.39 g/mol`, `max_phase = None`, `oral = False`) is a preclinical dual FMS/CSF1R and KIT receptor tyrosine kinase inhibitor (`PMID:23493555`) with **zero human clinical trials, zero FDA labels, and no human `%F` or PK data**. In preclinical rodent models (`PMID:23493555`, ChEMBL), oral gavage at **`40 mg/kg PO`** inhibited LPS-induced serum TNF-alpha (`85%`) and IL-6 (`75%`) and suppressed UUO renal macrophage inflammation (`77%`), though absolute rodent `%F` was not recorded in ChEMBL/EuropePMC abstracts.

### Plasma Cmax & Unbound Fraction vs Target Exposure
No human or quantitative rodent plasma `Cmax`, `AUC`, `t1/2`, or `%` PPB values were reported in retrieved ChEMBL or EuropePMC records. Crucially, ChEMBL documents **low aqueous solubility (`14,000 nM = 14 uM`)** alongside high lipophilicity (`ALogP = 5.18`, `Ro5 = 1`), predicting high PPB and limited unbound fraction. In ChEMBL, PLX647 potently inhibits **`KIT` (`IC50 = 16.0 nM`)** and **`CSF1R` (`IC50 = 28.0 nM`)**, whereas **zero 15-PGDH biochemical activity** is verified — and notably, OpenAgingLab MD simulation classified PLX647 as **`MARGINAL_BINDER` (`RMSD = 3.08 A`, `-10.323 kcal/mol`)**. PubChem BioAssay `AID 1345084` also flags sub-micromolar to micromolar antiproliferative hits (`0.112-39.8 uM` in gynecologic cancer screens).

### BBB Penetration & Tissue Distribution
With `MW = 382.39 Da` and `PSA = 53.60 A^2`, PLX647 has physicochemical features compatible with passive membrane permeation, yet PubChem `AID 1346987` flags P-glycoprotein substrate interaction (`18.4-20.6 uM`), and systemic CSF1R blockade risks indiscriminate depletion of tissue macrophages and CNS microglia (`PMID:24742461`, `PMID:27122585`).

### ClinicalTrials.gov Aging/Safety Cross-Check
ClinicalTrials.gov lists **0 trials** (**0 aging trials**). No human safety data exist; structurally related CSF1R/KIT inhibitors such as pexidartinib (`PMID:31602563`) carry boxed hepatotoxicity warnings, and potent `16-28 nM` KIT/CSF1R blockade suppresses myeloid/mast-cell and osteoclast homeostasis (`PMID:23493555`).

### Final PK Verdict
**`PK_LOW_EXPOSURE`**: Preclinical kinase probe PLX647 lacks human clinical PK or quantified unbound `Cmax`, has low aqueous solubility (`14 uM`, `ALogP = 5.18`), shows unstable **`MARGINAL_BINDER` (`3.08 A`)** docking without 15-PGDH IC50 verification, and hits `KIT`/`CSF1R` at `16-28 nM`.