<!-- task_key=pk_cmax_audit:15pgdh_BROAD_02048 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: GSK650394 -> 15-PGDH (`15pgdh_BROAD_02048`)

## Verdict: `PK_SAFETY_BLOCK`

## 1. Regulatory Status and Preclinical vs. Human PK
- **Identity & Status**: Unapproved preclinical pyrrolopyridine-benzoic acid `SGK1` inhibitor (`BROAD_02048`, PubChem `CID 25022668`, `WVSBGSNVCDAMCF-UHFFFAOYSA-N`, `CHEMBL558642`, `max_phase=None`, `oral=false`). OpenFDA returned not found; ClinicalTrials.gov v2 returned `0` trials.
- **Preclinical PK (`PMID:19497745`, `CHEMBL1152975`)**: Rat cassette dosing shows moderate-to-high clearance (`CL = 25.7 mL/min/kg`), `Vdss = 0.77 L/kg`, short **`t1/2 = 1.583 h`**, and oral `AUC = 313 ng·h/mL` (`DNAUC = 134 ng·h/mL/mg/kg`), limited by acyl-glucuronide formation/excretion (`PMID:19497745`).
- **Human PK Gaps**: Zero human PK (`Cmax`, `%F`, `fu`, `t1/2`, CSF) exists.

## 2. ChEMBL Properties, Potency, and Safety Blockers
- **ChEMBL (`CHEMBL558642`)**: `MW 382.46`, **`ALogP 6.25`** (`1` Ro5 violation), `PSA 65.98 Å²`, `HBD 2`, `QED 0.44`, `768` total bioactivities (`406` with `pChEMBL`).
- **Primary Targets vs. 15-PGDH**: Zero experimental `15-PGDH` (`HPGD`) activity (`-10.623 kcal/mol` docking only, `md_verdict: null`). Potently inhibits **`SGK1` (`IC50 = 13.0 nM`, `pChEMBL = 7.89`, `PMID:19497745`, `PMID:21699136`)**, `ENaC` sodium transport (`IC50 = 580 nM`, `PMID:19497745`, `PMID:40828585`), and `Aurora B` (`IC50 = 5.68 µM` human / `1.29 µM` *A. fumigatus*, `PMID:34894976`).
- **Safety Blockers**:
  1. **Cytotoxicity & Cell-Cycle Arrest**: Sanger viability profiling (`CHEMBL1201861`) shows sub-micromolar cytotoxicity in `Daoy` (`IC50 = 515.32 nM`) and `BFTC-905` (`784.55 nM`) cells (`BC-3 = 1,870.94 nM`), alongside Aurora B-mediated **G2/M mitotic arrest** in HeLa/HepG2 (`PMID:34894976`).
  2. **Cellular Vacuolization & Renal Ion Transport Block**: Induces **cytoplasmic vacuolization in human HEK293 cells at `>1 µM`** (`PMID:22858098`) and inhibits distal nephron `ENaC` / `Na+/K+-ATPase` transport (`PMID:40828585`).

## 3. Conclusion
- Sub-micromolar cytotoxicity (`515 nM`), HEK293 vacuolization (`>1 µM`), G2/M mitotic arrest, `13 nM` SGK1/ENaC disruption, rapid rat clearance (`t1/2 = 1.58 h`), and absent human PK dictate `PK_SAFETY_BLOCK`.