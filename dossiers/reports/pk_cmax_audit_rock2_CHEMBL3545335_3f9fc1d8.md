<!-- task_key=pk_cmax_audit:rock2_CHEMBL3545335 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: AG-13958 -> ROCK2 (`rock2_CHEMBL3545335`)

## Verdict: `PK_LOW_EXPOSURE`

## 1. Clinical Status, Route, and Human PK Gaps
- **Development Status**: Investigational kinase inhibitor (`AG-013,958`, `CHEMBL3545335`, `max_phase=2.0`, `oral=false`, `parenteral=false`, OpenFDA label not found) evaluated locally for subfoveal choroidal neovascularization in neovascular age-related macular degeneration (AMD; `NCT00090532`, `N=155`, Phase 1/2).
- **Trial Termination**: `NCT00090532` was **terminated due to lack of efficacy** (`PMID:18484796`, `PMID:20210371`).
- **Human PK & BBB Gaps**: **Zero published human PK data** (`dose`, `%F`, total/unbound `Cmax`, `t1/2`, `PPB`, or CSF/brain levels) exist in EuropePMC or ClinicalTrials.gov. Physicochemical properties show high lipophilicity and high polarity (`MW 467.51`, **`ALogP 5.31`**, `1` Ro5 violation, **`PSA 100.52 Å²`**, `HBD 3`, `QED 0.31`), disfavoring oral bioavailability and BBB entry.

## 2. ChEMBL Potency and Off-Target Safety Profile
- **Targets vs. ROCK2**: Annotated **VEGFR inhibitor (`CHEMBL2095227`)** with picomolar **VEGFR2 (`CHEMBL279`, `Ki = 0.04 nM`, `pChEMBL = 10.40`)** and **FGFR1 (`CHEMBL3650`, `Ki = 79.0 nM`, `pChEMBL = 7.10`)** potency (`CHEMBL3880421`). Zero experimental `ROCK2` bioactivity in ChEMBL; docking `-10.348 kcal/mol` (`md_verdict: null`).
- **Safety Implications**: Any hypothetical systemic exposure at levels sufficient for an unvalidated `ROCK2` target would massively saturate `0.04 nM` VEGFR2 (hypertension, proteinuria, hemorrhage, impaired wound healing), while no systemic dosing window has ever been established.

## 3. ClinicalTrials.gov & Audit Rationale
- **Trials**: `1` terminated AMD trial (`NCT00090532`); `0` aging-filtered or systemic trials.
- **Conclusion**: Abandoned ophthalmic AMD candidate with zero systemic dosing, zero published human `Cmax`/`%F`/`fu`, and poor Ro5/PSA properties enforces `PK_LOW_EXPOSURE`.