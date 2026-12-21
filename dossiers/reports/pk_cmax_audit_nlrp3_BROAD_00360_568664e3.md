<!-- task_key=pk_cmax_audit:nlrp3_BROAD_00360 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: Amuvatinib (MP-470) -> NLRP3 (`nlrp3_BROAD_00360`)

## Verdict: `PK_LOW_EXPOSURE`

## 1. Dosing, Formulation Bottlenecks, and PK
- **Clinical Dosing Regimen**: Tested orally as dry-powder capsules (`DPC`, `100–1,500 mg/day`, `NCT00894894`, `PMID:23178951`), then reformulated as lipid-suspension capsules (`LSC`) dosed at **`300 mg PO q8h` (`900 mg/day`)** in healthy volunteers (`PMID:22349808`), `100–800 mg/day` in Phase 1B combinations (`NCT00881166`, `PMID:24849582`), and **`300 mg PO TID`** + platinum-etoposide in Phase 2 SCLC (`NCT01357395`, `PMID:29113403`). OpenFDA label: not found.
- **Systemic Exposure, %F, and Food Effect**: In FIH (`PMID:23178951`), no DLTs occurred up to `1,500 mg/day` DPC because **"exposures were low and variable"**. In `58` healthy subjects (`PMID:22349808`), a high-fat meal increased DPC `Cmax` by **`183%`** and `AUC0-∞` by **`118%`**, while `LSC 300 mg q8h` increased AUC by ~`2/3`-fold safely without SAEs. Exact human `Cmax`, `%F`, `t1/2`, and `fu` were not published in retrieved abstracts.
- **BBB/CSF Penetration**: In nonhuman primates (`300 mg PO`, `PMID:20563581`), plasma `AUC = 1,690 ± 821 nM·h` and `t1/2 = 11.0 ± 3.4 h`, with **no measurable amuvatinib in CSF**.

## 2. ChEMBL Properties, Potency, and Off-Target Risks
- **ChEMBL (`CHEMBL2103851`)**: `max_phase=2.0`, `black_box_warning=0`, `withdrawn_flag=false`, `MW 447.52`, `ALogP 3.30`, `PSA 75.89 Å²`, `Ro5=0`, `QED 0.48`.
- **Targets vs. NLRP3**: Multi-kinase inhibitor (**c-Kit `IC50 = 1.6 µM`**, **PDGFRα `IC50 = 2.1–3.0 µM`**, Flt3, c-Met, AXL) that suppresses homologous recombination protein **RAD51** (`PMID:23178951`, `PMID:24849582`). Zero `NLRP3` bioactivity in ChEMBL; docking `-9.518 kcal/mol` (`STABLE_BINDER`, `RMSD 1.304 Å`).
- **Safety Notes**: Tolerated alone in HVs (`PMID:22349808`), but febrile neutropenia/diarrhea DLTs occurred with chemotherapy (`PMID:24849582`), and amuvatinib inhibited maturing human iPSC cortical neurons via **AXL/STAT3** suppression (`PMID:37428551`).

## 3. ClinicalTrials.gov & Audit Rationale
- **Trials**: `4` trials (`NCT00894894`, `NCT00881166`, `NCT01357395` failed primary endpoint, `NCT00504205` terminated/withdrawn); `0` aging/NLRP3 studies.
- **Conclusion**: Unquantified human `Cmax`/`%F`/`fu`, low/variable DPC absorption, `0` NHP CSF penetration, and RAD51/RTK liabilities warrant `PK_LOW_EXPOSURE`.