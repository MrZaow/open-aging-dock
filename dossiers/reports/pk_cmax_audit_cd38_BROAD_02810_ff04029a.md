<!-- task_key=pk_cmax_audit:cd38_BROAD_02810 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: MK-2295 (NGD-8243) -> CD38 (`cd38_BROAD_02810`)

## Verdict: `PK_LOW_EXPOSURE`

## 1. Clinical Dosing, Oral Bioavailability (%F), and PK Data Gaps
- **Clinical Development**: Evaluated in a single registered trial, **`NCT00387140`** (Phase 2 postoperative dental pain, `n=89`, `COMPLETED`, `hasResults=false`, no dose arms disclosed). OpenFDA label: not found.
- **Human PK Gaps**: **Zero** published human `Cmax`, `AUC`, `%F`, `t1/2`, `Tmax`, plasma protein binding (`fu`), or CSF/BBB measurements exist in EuropePMC (`1` review `PMID:19481638` only lists MK2295 as a clinical TRPV1 candidate).
- **Preclinical PK (`CHEMBL214796`)**: In rat, IV dosing (`2.7–3.0 mg/kg`) gave `t1/2 = 8.0–8.1 h`, `CL = 23.0 mL/min/kg`, `Vdss = 12.5–13.0 L/kg`, `F = 99%` (vehicle-optimized), whereas `2.0 mg/kg PO` AUC varied nearly **12-fold by formulation** (`121 ng·h/mL` in `0.5%` methylcellulose vs `1,426 ng·h/mL` in `2%` TPGS), reflecting extreme lipophilicity (**`ALogP 6.47`**, `MW 434.34`, `PSA 50.70 Å²`, `1` Ro5 violation).

## 2. ChEMBL Properties, Potency, and Off-Target Risks
- **ChEMBL (`CHEMBL214796`)**: `max_phase=2.0`, `black_box_warning=0`, `withdrawn_flag=false`, `QED 0.38`, `hERG` inhibition `8.0%` (no IC50).
- **Targets vs. CD38**: Sub-nanomolar **TRPV1 (`CHEMBL4794`) antagonist (`IC50 = 0.8–1.1 nM` human, `1.4 nM` rat)**; zero `CD38` bioactivity in ChEMBL (`5` total records); docking `-10.812 kcal/mol` (`STABLE_BINDER`, `RMSD 1.738 Å`).
- **Safety Notes**: Clinical TRPV1 antagonists as a class carry thermoregulation/hyperthermia and noxious heat-perception liabilities (`PMID:19481638`, `PMID:41722000`), though MK-2295's own clinical PK/AE outcomes remain unpublished.

## 3. ClinicalTrials.gov & Audit Rationale
- **Trials**: `1` study (`NCT00387140`); `0` aging or CD38 studies.
- **Conclusion**: Complete absence of verifiable human PK (`Cmax`, `%F`, `t1/2`, `fu`), `ALogP 6.47` vehicle-dependent absorption, and `0.8–1.1 nM` TRPV1 antagonism dictate `PK_LOW_EXPOSURE`.