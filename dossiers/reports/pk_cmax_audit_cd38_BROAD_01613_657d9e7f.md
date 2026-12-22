<!-- task_key=pk_cmax_audit:cd38_BROAD_01613 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: endo-IWR-1 (`BROAD_01613` / `IWR-1-endo`) -> CD38 (`cd38_BROAD_01613`)

## Verdict: `PK_LOW_EXPOSURE`

## 1. Regulatory Status and Preclinical PK / BBB Instability
- **Identity & Regulatory**: Preclinical Wnt/tankyrase tool (`CHEMBL562310` via InChIKey `ZGSXEXBYLJIOGF-ALFLXDJESA-N`, PubChem `CID 44483163`, `max_phase=null`, `oral=false`). **OpenFDA returned not found**; **ClinicalTrials.gov returned `0` trials**.
- **Human PK Gaps & Mouse Microdialysis PK (`PMID:36080214` / `PMC9457781`)**: **Zero human `Cmax`, `%F`, `fu`, `t1/2`, or CSF PK** exist. In a validated CD-1 nude mouse cerebral microdialysis study (`30 mg/kg` IP), `IWR-1-endo` was **extremely unstable in murine plasma** (requiring immediate pH `1.5` acidification) and achieved total plasma **`AUC = 1,915 h·ng/mL`** vs. unbound brain ECF **`AUC = 45.4 h·ng/mL`**, yielding a **poor brain ECF-to-plasma partition coefficient `Kp = 0.024`** (`MW 409.45`, `ALogP 3.80`, `PSA 79.37 Å²`, `0` Ro5 violations, `QED 0.53`).

## 2. ChEMBL Bioactivity and Safety Context
- **On/Off-Target Potency (`CHEMBL562310`, `118` activities)**: **Zero `CD38` bioactivity** in ChEMBL (docking `-10.809 kcal/mol`, `md_verdict: STABLE_BINDER`, `RMSD = 1.834 Å`). Inhibits **tankyrase-2** (`IC50 = 38–56 nM`, `pChEMBL = 7.42`, `PMID:23316926`, `24527792`), **tankyrase-1** (`IC50 = 131 nM`, `pChEMBL = 6.88`, `PMID:22233320`), and weak `HT-29` (`IC50 = 9,520 nM`), with no ChEMBL hERG record. Chronic systemic Wnt/tankyrase blockade also carries known intestinal/bone homeostasis liabilities.

## 3. Audit Conclusion
- Preclinical probe with zero human PK, documented plasma instability, `Kp = 0.024` CNS exposure (`PMID:36080214`), and zero `CD38` activity (`PK_LOW_EXPOSURE`).