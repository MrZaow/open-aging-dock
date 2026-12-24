<!-- task_key=pk_cmax_audit:nlrp3_BROAD_01613 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: endo-IWR-1 (`IWR-1-endo` / `IWR-1`) -> NLRP3 (`nlrp3_BROAD_01613`)

## Verdict: `PK_LOW_EXPOSURE`

## 1. Development Status, Plasma Instability, and Human PK Gaps
- **Clinical & Regulatory Status**: Preclinical Wnt/tankyrase chemical tool (`CHEMBL562310` exact stereoisomer match, `max_phase=null`, `oral=false`, `parenteral=false`; **OpenFDA returned not found**; **ClinicalTrials.gov returned `0` trials**).
- **Human PK & Murine Plasma Instability**: **Zero human clinical dosing, plasma `Cmax`, oral `%F`, plasma `fu`, `t1/2`, or human CSF PK** exist. In a validated LC-MS/MS murine PK and cerebral microdialysis study (`PMID:36080214`), **`IWR-1-endo` was extremely unstable in murine plasma**, requiring sample acidification to `pH 1.5` immediately upon collection to prevent rapid degradation (`MW 409.45`, `ALogP 3.80`, `PSA 79.37 Å²`, `HBD 1`, `0` Ro5 violations, `QED 0.53`).

## 2. ChEMBL Bioactivity and Safety Context
- **ChEMBL (`CHEMBL562310`)**: `118` total records (`black_box_warning=0`, `withdrawn_flag=false`); **zero `NLRP3` bioactivity** (docking `-10.267 kcal/mol`, `md_verdict: null`) and zero `hERG` records.
- **Verified Potencies & Cytotoxicity**:
  - **Canonical Wnt3 reporter** (HEK293T): `IC50 = 26.0 nM` (`pChEMBL = 7.58`, `PMID:22191557`).
  - **Human Tankyrase 2 (`TNKS2`, `CHEMBL6154`)**: **`IC50 = 38.0 nM`** (`pChEMBL = 7.42`, `PMID:23316926`; mouse `56.0 nM`, `PMID:24527792`).
  - **Human Tankyrase 1 (`TNKS1`, `CHEMBL6164`)**: **`IC50 = 131.0 nM`** (`pChEMBL = 6.88`, `PMID:22233320`, `PMID:24527792`).
  - Selective over `PARP2` (`IC50 = 35,000 nM`) and `PARP1` (`100,000 nM`, `PMID:22233320`).
  - **Low Baseline Cytotoxicity (`PMID:24950489`)**: `HT-29` and `A549 GI50 > 100,000 nM`, `HepG2 GI50 = 95,400 nM`, `LoVo GI50 = 63,100 nM`, though chronic systemic Wnt blockade risks adult intestinal crypt stem-cell homeostasis (`PMID:29169144`, `PMID:24981364`).

## 3. Audit Conclusion
- Preclinical Wnt/tankyrase tool with extreme plasma instability (`PMID:36080214`), zero human PK, zero clinical trials, and zero `NLRP3` bioactivity (`PK_LOW_EXPOSURE`).