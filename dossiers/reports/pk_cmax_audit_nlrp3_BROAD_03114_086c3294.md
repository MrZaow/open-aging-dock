<!-- task_key=pk_cmax_audit:nlrp3_BROAD_03114 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: NVP-BSK805 (`BROAD_03114`) -> NLRP3 (`nlrp3_BROAD_03114`)

## Verdict: `PK_SAFETY_BLOCK`

## 1. Regulatory Status, Physicochemistry, and Human PK Gaps
- **Identity & Regulatory**: Preclinical 2,8-diaryl-quinoxaline JAK2 inhibitor (`CHEMBL1092926` via InChIKey `IBPVXAOOVUAOKJ-UHFFFAOYSA-N`, PubChem `CID 46398810`, `max_phase=null`, `oral=false`). **OpenFDA returned not found**; **ClinicalTrials.gov returned `0` trials**.
- **Human PK Gaps**: **Zero human `Cmax`, oral `%F`, `fu`, `t1/2`, or CSF PK** exist in EuropePMC (`MW 490.56`, `ALogP 4.20`, `PSA 68.10 Å²`, `0` Ro5 violations, `QED 0.45`).

## 2. ChEMBL Bioactivity and Metabolic / Genotoxic / Cytopenia Blockers
- **On/Off-Target Potency (`CHEMBL1092926`, `46` activities)**: **Zero `NLRP3` bioactivity** in ChEMBL (docking `-9.329 kcal/mol`, `md_verdict: STABLE_BINDER`, `RMSD = 1.33 Å`). Ultra-potent **JAK2** inhibitor (**`IC50 = 0.48 nM`**, `pChEMBL = 9.32`), hitting **TYK2** (`10.76 nM`), **JAK3** (`18.68 nM`), and **JAK1** (`31.63 nM`, `PMID:32120325`), plus **ABL1** (`80 nM`, `PMID:20231096`).
- **Documented Toxicity Blockers (`PMID:29867515`, `32158193`, `35562984`)**: In mice (`PMID:29867515`/`PMC5962752`), chronic IP and ICV `NVP-BSK805` blocked hypothalamic leptin-STAT3 signaling, **inducing hyperphagia and increased fat mass/adiposity**. `PMID:32158193` (`PMC7047839`) showed `NVP-BSK805` increases DNA double-strand breaks, inhibits DNA repair, and triggers G2/M or G0/G1 cell-cycle arrest, while `0.48–31.6 nM` pan-JAK suppression drives severe hematopoietic cytopenia and immunosuppression.

## 3. Audit Conclusion
- `0.48 nM` JAK2/pan-JAK suppression, leptin-blockade adiposity, DSB/cell-cycle toxicity, and zero human PK enforce `PK_SAFETY_BLOCK`.