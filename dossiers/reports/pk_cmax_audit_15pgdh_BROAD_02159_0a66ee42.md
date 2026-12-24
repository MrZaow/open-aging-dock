<!-- task_key=pk_cmax_audit:15pgdh_BROAD_02159 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: I-BRD9 (`GSK602` / `CS-5587`) -> 15-PGDH (`15pgdh_BROAD_02159`)

## Verdict: `PK_LOW_EXPOSURE`

## 1. Development Status, PK Gaps, and Physicochemical Profile
- **Clinical & Regulatory Status**: Preclinical epigenetic chemical probe (`CHEMBL3769507`, `max_phase=null`, `oral=false`, `parenteral=false`; **OpenFDA returned not found**; **ClinicalTrials.gov returned `0` trials**).
- **Human PK (`%F`, `Cmax`, `fu`, BBB)**: **Zero human clinical dosing, plasma `Cmax`, oral `%F`, plasma `fu`, `t1/2`, or human CSF/BBB PK** data exist. Discovered by GSK as an *in vitro* cellular probe (`PMID:25856009`), with subsequent medicinal chemistry (`PMID:41477332`) modifying the scaffold (`10m`/`Y22073`) specifically to achieve adequate metabolic stability, solubility, and oral PK for *in vivo* AML models (`MW 497.56`, `ALogP 4.26`, `PSA 92.02 Å²`, `HBA 6`, `HBD 2`, `0` Ro5 violations, `QED 0.42`).

## 2. ChEMBL Bioactivity and Safety Context
- **ChEMBL (`CHEMBL3769507`)**: `305` total records (`black_box_warning=0`, `withdrawn_flag=false`); **zero `15-PGDH` bioactivity** (docking `-9.741 kcal/mol`, `STABLE_BINDER`, `RMSD 1.92 Å`). One `hERG` record has no numeric `IC50` reported.
- **Verified Potencies**: Ultra-potent **BRD9 bromodomain** inhibitor (**`Kd = 1.995 nM`**, `Ki = 1.995 nM`, `pChEMBL = 8.70`, `HTRF IC50 = 10.4 nM`, `PMID:25856009`, `PMID:32410449`), with secondary activity on `CECR2` (`Kd = 140 nM`, `IC50 = 195.6 nM`), `BRD7` (`Kd = 148 nM`, `PMID:32091206`), `CREBBP` (`Kd = 740 nM`), `EP300` (`Kd = 770 nM`), and `BRD4` (`IC50 = 5,012 nM`).
- **Cellular & Epigenetic Effects**: Antiproliferative in SMARCB1-deficient rhabdoid tumor lines (`G-401 IC50 = 6,100 nM`, `KD 7,100 nM`, `BT-12 8,200 nM`, `CHLA-266 13,300 nM`, `PMID:28714904`) and AML cells (`PMID:35116642`), impairs RAD54-mediated homologous recombination DNA repair (`PMID:32457312`), and blocks osteoblast differentiation (`PMID:41326797`), while sparing PBMC/astrocyte viability acutely (`PMID:42349121`).

## 3. Audit Conclusion
- Preclinical BRD9 probe (`Kd 2.0 nM`) with zero human PK, zero clinical trials, suboptimal oral PK/solubility, and zero `15-PGDH` bioactivity (`PK_LOW_EXPOSURE`).