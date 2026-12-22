<!-- task_key=pk_cmax_audit:cd38_BROAD_00962 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Clinical Exposure Audit — CDPPB (`cd38_BROAD_00962`)

### 1. Verdict & Rationale
**Verdict: `PK_LOW_EXPOSURE`**
CDPPB (`CHEMBL190270`) is a preclinical metabotropic glutamate receptor 5 (`mGluR5`) positive allosteric modulator (`CT=0`, `OpenFDA=0`) lacking any human PK (`Cmax`, `AUC`, `t1/2`). Despite `STABLE_BINDER` MD stability on CD38 (`-10.82 kcal/mol`, `RMSD 1.709 Å`), there is no verified human systemic exposure and nanomolar CNS mGluR5 modulation dominates in vivo pharmacology.

### 2. Live API Evidence
- **ChEMBL (`CHEMBL190270`)**: `MW 364.41`, `ALogP 4.66`, `PSA 70.71 Å²`, `HBD 1`, `HBA 4`, `Ro5=0`. Potency: `human mGluR5 EC50 = 10.0 nM` (`PMID:15537338` / `CHEMBL1138840`), `27.0 nM` (`PMID:24050755` / `CHEMBL2429814`), `176–178 nM` (`PMID:23947773`), `[3H]-MPEP Ki = 250 nM` (`PMID:21067920`). Cytotoxicity screens (`CHEMBL4689842` HEK293T/U2OS/fibroblast; `CHEMBL4303101`) showed no overt viral/general cytoprotection. **0 CD38 assays**.
- **ClinicalTrials.gov v2**: `0` registered trials.
- **EuropePMC**: Widely dosed in rodents (`2.5–30 mg/kg` IP/SC, `PMID:34217728`, `PMID:29936568`, `PMID:26721467`) for neurobehavioral studies, with no human PK reported. Notably, `PMID:38338372` (2024) reports CDPPB promoted **eNOS dimer dissociation/uncoupling** in mouse brain and exaggerated amnesia at `5 mg/kg`.
- **OpenFDA**: 0 drug labels, 0 adverse event reports.

### 3. Target Engagement & Safety Window
Absence of human PK, lipophilic CNS distribution (`ALogP 4.66`), `10–27 nM` mGluR5 PAM potency, and eNOS uncoupling risk preclude reliable peripheral CD38 inhibition.