<!-- task_key=pk_cmax_audit:rock2_CHEMBL2103876 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: Mapracorat -> ROCK2 (`rock2_CHEMBL2103876`)

## Verdict: `PK_LOW_EXPOSURE`

## 1. Dosing, Route of Administration, and Systemic PK Gaps
- **Clinical Regimen & Route**: Strictly **topical ophthalmic and dermatologic** selective glucocorticoid receptor agonist (`BOL-303242-X`, `ZK 245186`, `CHEMBL2103876`, `max_phase=3.0`, `oral=false`, `parenteral=false`, OpenFDA label not found). Evaluated as `0.3%–3%` ophthalmic suspension QD/BID/QID for up to 14 days–12 weeks (`NCT01736462`, `NCT01289431`, `NCT00905450`, `NCT01230125`, `NCT01163643`) and `0.1%` topical ointment for atopic dermatitis/psoriasis (`NCT00944632`, `NCT01228513`, `NCT03399526`, `NCT01408511` HPA-axis study).
- **PK Parameters (`%F`, `Cmax`, `PPB`, `t1/2`)**: No oral or parenteral human dosing exists; systemic plasma `Cmax` (total/unbound), oral `%F`, `t1/2`, and plasma protein binding are **unpublished** in retrieved EuropePMC and ClinicalTrials.gov records, consistent with its design as a locally acting soft SEGRA (`PMID:19422381`, `PMID:25373600`).
- **Physicochemistry & BBB**: Lipophilic (`MW 462.49`, **`ALogP 5.69`**, `1` Ro5 violation, `PSA 54.38 Å²`, `HBD 2`, `QED 0.46`); zero human CNS/CSF PK data.

## 2. ChEMBL Properties, Potency, and Safety Profile
- **Targets vs. ROCK2**: Annotated **Glucocorticoid receptor (`CHEMBL2034`)** agonist (`PMID:27425245` canine PBMC TNFα `IC50 ~0.2 nM`; `PMID:20011631`, `PMID:20824100`). Zero experimental `ROCK2` bioactivity in ChEMBL; docking `-10.389 kcal/mol` (`md_verdict: null`).
- **Safety**: In Phase 3 cataract inflammation `NCT01230125` (`n=207` mapracorat `3%` vs `104` vehicle), `1` SAE (`cystoid macular edema`) and ocular AEs (`eye pain` `9/207`, `corneal edema` `5/207`) occurred; Phase 3 `NCT01298752` halted prematurely. GR-class ocular hypertension and HPA-axis suppression remain monitored risks (`PMID:38274668`).

## 3. ClinicalTrials.gov & Audit Rationale
- **Trials**: `13` ophthalmic/dermatology trials (`0` aging-filtered trials); zero systemic ROCK2 or geroprotection studies.
- **Conclusion**: Absence of oral/systemic formulation, unpublished systemic `Cmax`/`%F`/`fu`, and local topical soft-SEGRA design mandate `PK_LOW_EXPOSURE`.