<!-- task_key=pk_cmax_audit:rock2_CHEMBL5314961 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: Ocedurenone (KBP-5074) -> ROCK2 (`rock2_CHEMBL5314961`)

## Verdict: `PK_LOW_EXPOSURE`

## 1. Dosing, Oral Bioavailability (%F), and Human Plasma Exposure
- **Clinical Dosing Regimen**: Investigational oral tablet `0.25 mg` or `0.5 mg` once daily for uncontrolled hypertension in stage 3b/4 CKD (Phase 2b BLOCK-CKD `NCT03574363`, `PMID:37471468`; Phase 3 CLARION-CKD `NCT04968184`, terminated for interim futility; `OpenFDA` not found).
- **Bioavailability (%F) & Clearance**: Steady oral absorption (`Tmax = 3–4 h`) and prolonged biphasic elimination (`t1/2 = 60.3 h` in DDI `PMID:37357226` / `PMC10322960`; `65.7 h` in normal hepatic function vs `75.6 h` in moderate hepatic impairment `PMID:38329646` / `PMC10904433`). Primarily cleared by CYP3A4 (itraconazole `+104%` AUC0-inf, rifampin `-84%` AUC0-inf; `CL/F = 0.625–0.725 L/h`, `Vz/F = 59.2–63.1 L`). Absolute `%F` is unpublished (`NCT03340753`, `NCT04634812`).
- **Total & Unbound Plasma Cmax (`MW = 504.03 g/mol`)**:
  - Single `0.5 mg` oral dose: geometric mean **`Cmax = 9.14 ng/mL`** (`18.1 nM`, `n=24`, `PMC10322960`) and **`9.74 ng/mL`** (`19.3 nM`, `n=6` normal hepatic, `PMC10904433`).
  - Steady state (`0.5 mg QD`, `PMC10322960`): plasma **`Cmax = 32–40 ng/mL` (`63.5–79.4 nM`)**.
  - **Protein Binding**: Ex vivo equilibrium dialysis (`PMC10904433`) quantified **`>99.7%` plasma protein binding (`fu = 0.115%–0.296%`)**, restricting **unbound steady-state `Cmax` to `~0.07–0.24 nM` (`<0.25 nM`)**.
- **BBB Penetration**: Substrate of **P-gp (`MDR1` net efflux ratio `17.23`)** and **BCRP (`net ER = 5.63`)** (`PMC10322960`), with `PSA = 92.82 Å²` and `MW = 504.03`, limiting CNS entry; no human CSF data reported.

## 2. ChEMBL Properties, Potency, and Safety Profile
- **ChEMBL (`CHEMBL5314961`)**: Phase `3.0`, `oral=false`, `parenteral=false`, `black_box_warning=0`, `withdrawn_flag=false`, `MW 504.03`, `ALogP 4.55`, `PSA 92.82`, `1` Ro5 violation, `QED 0.66`, `0` structural alerts.
- **Targets vs. ROCK2**: Nonsteroidal mineralocorticoid receptor antagonist (`0` bioactivity records in ChEMBL; `0` `ROCK2` or `hERG` data).
- **Safety**: Single `0.5 mg` doses were well tolerated (`PMID:38329646`), and BLOCK-CKD (`PMID:37471468`) had low hyperkalemia discontinuations, though Phase 3 `NCT04968184` (`N=666`) recorded `40/154` SAEs in DB KBP-5074 vs `18/154` placebo and terminated for futility.

## 3. ClinicalTrials.gov & Audit Rationale
- **Trials**: `9` trials (`NCT02837237`, `NCT02228733`, `NCT03574363`, `NCT04968184` terminated), `0` aging trials.
- **Conclusion**: Sub-milligram dosing (`0.25–0.5 mg QD`) and `>99.7%` PPB (`fu < 0.3%`) cap unbound `Cmax` at `<0.25 nM` alongside P-gp/BCRP efflux, enforcing `PK_LOW_EXPOSURE`.