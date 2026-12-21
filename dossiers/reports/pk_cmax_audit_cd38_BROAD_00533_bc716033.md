<!-- task_key=pk_cmax_audit:cd38_BROAD_00533 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: AZD3839 -> CD38 (`cd38_BROAD_00533`)

## Verdict: `PK_SAFETY_BLOCK`

## 1. Dosing, Oral PK, and CNS Penetration
- **Clinical Dosing Regimen**: Single ascending oral doses (**`1–300 mg` PO**) evaluated in `54` young healthy volunteers (`NCT01348737`, `n=72` total enrolled, `COMPLETED`, `hasResults=false`, `PMID:27129013`, `PMID:24917547`). OpenFDA label: not found.
- **Human PK & PD (`PMID:27129013`)**: Displayed **non-linear human PK** modeled via three-compartment kinetics with a saturated binding compartment and dose-dependent bioavailability increase (`%F`, `Cmax`, `t1/2`, and human `fu` numerical values were not printed in the retrieved abstract). Reduced plasma Aβ40 (`EC50 = 46 nM`) and Aβ42 (`EC50 = 59 nM`) up to `~55%`, quantitatively matching preclinical models.
- **Preclinical ADME & BBB (`CHEMBL2177913`, `PMID:23048024`)**: Mouse `80 µmol/kg PO`: `F = 73.0%`, `t1/2 = 1.5 h`, `fu,plasma = 0.027`, `fu,brain = 0.079`, **`Kpuu,brain = 0.7`** (`free brain = 119 nM` vs `free plasma = 170 nM`), lowering brain and CSF Aβ in mouse, guinea pig, and NHP.

## 2. ChEMBL Properties, Potency, and Safety Blockers
- **ChEMBL (`CHEMBL2177913`)**: `max_phase=1.0`, `black_box_warning=0`, `withdrawn_flag=false`, `MW 431.42`, `ALogP 4.63`, `PSA 77.05 Å²`, `HBD 1`, `Ro5=0`, `QED 0.51`.
- **Targets vs. CD38**: Sub-nanomolar **BACE1 (`IC50 = 0.6–35.1 nM`, `Ki = 25.7 nM`)** and **BACE2 (`IC50 = 0.9 nM`, `Ki = 370 nM`)** inhibitor; **`hERG` (`KCNH2`, `CHEMBL240`) `IC50 = 4,800 nM`** (`pChEMBL = 5.32`, `280×` margin vs SH-SY5Y BACE1 IC50). Zero `CD38` bioactivity (`8` ChEMBL records); docking `-10.846 kcal/mol` (`STABLE_BINDER`, `RMSD 1.099 Å`).
- **Safety Blockers**:
  - **Clinical QTcF Prolongation**: Dose-dependent **QTcF prolongation in humans (mean `+20 ms` at `300 mg` SAD, `PMID:27129013`)**, concordant with hERG (`4.8 µM`), guinea pig MAP, and dog telemetry (`PMID:24917547`).
  - **CYP3A4 TDI & BACE1/2 Class Risk**: Regulatory-assay **time-dependent inhibition of CYP3A4** (`PMID:23073735`), BACE2 depigmentation liability (`PMID:29199322`), and failed/halted BACE1 class cognitive safety (`PMID:42212298`).

## 3. ClinicalTrials.gov & Audit Rationale
- **Trials**: `1` SAD study (`NCT01348737`, no results posted); `0` aging/CD38 studies.
- **Conclusion**: Clinical QTcF prolongation (`+20 ms`), `4.8 µM` hERG blockade, CYP3A4 TDI, and non-linear PK enforce `PK_SAFETY_BLOCK`.