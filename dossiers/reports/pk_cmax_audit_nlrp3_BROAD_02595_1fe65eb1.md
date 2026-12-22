<!-- task_key=pk_cmax_audit:nlrp3_BROAD_02595 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: LY2109761 -> NLRP3 (`nlrp3_BROAD_02595`)

## Verdict: `PK_SAFETY_BLOCK`

## 1. Regulatory Status and Preclinical vs. Human PK
- **Identity & Status**: Unapproved preclinical dihydropyrrolopyrazole dual `TGFBR1/TGFBR2` kinase inhibitor (`BROAD_02595`, PubChem `CID 11655119`, `IHLVSLOZUHKNMQ-UHFFFAOYSA-N`, CAS `700874-71-1`, `CHEMBL260015`, `max_phase=None`, `oral=false`). OpenFDA returned not found; ClinicalTrials.gov v2 returned `0` trials.
- **Preclinical DMPK (`PMID:18314943`, `CHEMBL1144852`)**:
  - **Low Oral Bioavailability & Low Exposure**: Rat `10 mg/kg PO` gave **`%F = 21.0%`** and `AUC = 1,000 ng·h/mL`; in Calu6-xenografted mice at `75 mg/kg PO` (`4 h`), plasma concentration was only **`Cp = 0.11 µM` (`110 nM`)**.
  - **Metabolic Instability & Permeability**: Poor **human liver microsomal stability (`27.0%` remaining** vs. `58.0%` in rat microsomes) and moderate-low `Caco-2` permeability (`28.0%`).
- **Human PK Gaps**: Zero human `Cmax`, `%F`, `fu`, `t1/2`, or CSF PK exists.

## 2. ChEMBL Properties, Potency, and Safety Blockers
- **ChEMBL (`CHEMBL260015`)**: `MW 441.54`, `ALogP 3.82`, `PSA 65.30 Å²`, `HBD 0`, `0` Ro5 violations, `QED 0.45`, `89` bioactivities (`11` with `pChEMBL`).
- **Primary Targets vs. NLRP3**: Zero `NLRP3` bioactivity (`-9.341 kcal/mol`, `STABLE_BINDER`, `1.538 Å` RMSD). Potently inhibits **`TGFBR1` (`IC50 = 3.7 nM` `PMID:29422332`; `Ki/IC50 = 38 nM` `PMID:32092587`, `PMID:38626523`; `69 nM` `PMID:18314943`)** and **`TGFBR2` (`IC50 = 190 nM`, `PMID:29422332`)**, plus `p38alpha` (`89%`), `MKK6` (`80%`), `Lck` (`69%`), and `JNK3` (`68%`) at `20 µM` (`PMID:18314943`).
- **Safety Blockers**:
  1. **Sub-Micromolar Non-Tumor Cytotoxicity (`PMID:18314943`)**: Suppresses proliferation of mink lung epithelial `Mv1Lu` cells (**`IC50 = 180 nM`**) and mouse `NIH3T3` fibroblasts (**`IC50 = 210 nM`**), on par with its mouse `IVTI EC50 = 236 nM`.
  2. **Pleiotropic TGF-β Blockade Liabilities**: Suppresses homeostatic TGF-β tumor-suppressive/vascular signaling (`PMID:41615651`).

## 3. Conclusion
- Rapid human microsomal turnover (`27%`), low rat `%F = 21%` / mouse `Cp = 110 nM`, `180–210 nM` cytotoxicity, `3.7 nM` `TGFBR1` blockade, and absent human PK dictate `PK_SAFETY_BLOCK`.