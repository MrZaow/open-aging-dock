<!-- task_key=pk_cmax_audit:nlrp3_BROAD_02032 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: GSK2656157 -> NLRP3 (`nlrp3_BROAD_02032`)

## Verdict: `PK_LOW_EXPOSURE`

## 1. Development Status, Physicochemical Profile, and Human PK Gaps
- **Clinical & Regulatory Status**: Preclinical kinase inhibitor (`CHEMBL2441340`, `max_phase=null`, `oral=false`, `parenteral=false`; **OpenFDA returned not found**; **ClinicalTrials.gov returned `0` trials**).
- **Human PK (`%F`, `Cmax`, `fu`, BBB)**: **Zero human clinical dosing, plasma `Cmax`, oral `%F`, plasma `fu`, `t1/2`, or human CSF/BBB PK** exist in EuropePMC or ClinicalTrials.gov. Developed via lipophilicity optimization of GSK2606414 for mouse tumor xenograft studies (`PMID:24900593`, `PMID:23333938`; `MW 416.46`, `ALogP 3.19`, `PSA 89.93 Å²`, `HBA 6`, `HBD 1`, `0` Ro5 violations, `QED 0.55`).

## 2. ChEMBL Bioactivity and Pharmacology Context
- **ChEMBL (`CHEMBL2441340`)**: `90` total records (`black_box_warning=0`, `withdrawn_flag=false`); **zero direct `NLRP3` bioactivity** (docking `-9.74 kcal/mol`, `STABLE_BINDER`, `RMSD 1.939 Å`) and zero `hERG` records. Weak CYP inhibition (`CYP3A4 19,700 nM`, `CYP2C9 24,700 nM`, `CYP2C8/2D6/2C19/1A2 > 25,000 nM`, `PMID:24900593`).
- **Verified Picomolar/Nanomolar Off-Targets**:
  - **TNF-mediated necroptosis** (mouse L929sAhFas): **`IC50 = 0.1 nM`** (`pChEMBL = 10.00`, `PMID:36346971`).
  - **PERK (`EIF2AK3`, `CHEMBL6030`)**: **`IC50 = 0.8–0.9 nM`** (`pChEMBL = 9.10`, `PMID:24900593`, `PMID:23333938`; cellular `10–30 nM`).
  - **RIPK1 (`CHEMBL5464`, human)**: **`IC50 = 69.1 nM`** (`pChEMBL = 7.16`, `PMID:36346971`; corroborating `PMID:28452996`).
  - **HRI (`460 nM`), PKR (`905 nM`), GCN2 (`3,388 nM`)** (`PMID:24900593`).
- **Mechanistic Confounders**: Beyond antiangiogenic antitumor activity (`PMID:23333938`) and RIPK1 promiscuity (`PMID:28452996`), micromolar GSK2656157 paradoxically **activates the integrated stress response via direct GCN2 activation** (`PMID:37684277`), and reduces macrophage pyroptosis indirectly via ER-stress PERK suppression (`PMID:40665414`).

## 3. Audit Conclusion
- Preclinical `0.8 nM` PERK / `69 nM` RIPK1 probe with zero human PK, zero clinical trials, and zero direct `NLRP3` bioactivity (`PK_LOW_EXPOSURE`).