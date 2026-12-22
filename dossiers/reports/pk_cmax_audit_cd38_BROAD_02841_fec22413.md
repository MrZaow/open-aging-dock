<!-- task_key=pk_cmax_audit:cd38_BROAD_02841 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: ML298 -> CD38 (`cd38_BROAD_02841`)

## Verdict: `PK_LOW_EXPOSURE`

## 1. Regulatory Status, Preclinical DMPK, and Human PK Gaps
- **Identity & Status**: Preclinical MLPCN probe (`BROAD_02841`, `VU0462225-2`, PubChem `CID 53393916`, `XAPVAKKLQGLNOY-UHFFFAOYSA-N`, CAS `1426916-02-0`, `CHEMBL1907089`, `max_phase=None`, `oral=false`). OpenFDA returned not found; ClinicalTrials.gov v2 returned `0` trials.
- **Preclinical DMPK (`PMID:23445448`, `CHEMBL2321744`)**:
  - **Plasma Protein Binding & Clearance**: High human plasma protein binding (**`fu = 0.03`**, `97%` bound; rat `fu = 0.05`), moderate-to-high microsomal clearance (`HLM CL = 17.8 mL/min/kg`; `RLM CL = 60.9 mL/min/kg`).
  - **Systemic & CNS Exposure**: Mouse `10 mg/kg IP` (`0–6 h`) yielded `plasma AUC = 1.55 µM·h` (`lung AUC = 1,993.59 ng·h/mL`) and very low **`brain AUC = 34.6 ng·h/mL`** (**`brain/plasma AUC ratio = 0.05`**), confirming poor BBB penetration.
- **Human PK Gaps**: Zero human PK (`Cmax`, oral `%F`, `t1/2`) is published.

## 2. ChEMBL Properties, Potency, and Safety Profile
- **ChEMBL (`CHEMBL1907089`)**: `MW 432.45`, `ALogP 2.26`, `PSA 64.68 Å²`, `HBD 2`, `0` Ro5 violations, `QED 0.76`, `34` bioactivities (`5` with `pChEMBL`).
- **Primary Targets vs. CD38**: Zero `CD38` bioactivity (`-10.662 kcal/mol`, `STABLE_BINDER`, `1.23 Å` RMSD). Selective **`PLD2` inhibitor (`IC50 = 355 nM`, `pChEMBL = 6.45`, `PMID:23445448`, `PMID:30528979`)** vs. `PLD1` (`IC50 >= 20,000 nM`).
- **Safety / Off-Targets (`PMID:23445448`)**: Non-cytotoxic to U87MG cells up to `10 µM`, `hERG IC50 > 20,000 nM`, `CYP2C9/1A2 IC50 > 30,000 nM`, `CYP2D6 IC50 = 7,900 nM`, `CYP3A4 IC50 = 17,600 nM` (`>50%` binding at `10 µM` on MOR, KOR, hERG).

## 3. Conclusion
- Unpublished human PK, `97%` human PPB (`fu = 0.03`), rapid rat clearance (`60.9 mL/min/kg`), poor brain penetration (`0.05` ratio), and zero `CD38` hits dictate `PK_LOW_EXPOSURE`.