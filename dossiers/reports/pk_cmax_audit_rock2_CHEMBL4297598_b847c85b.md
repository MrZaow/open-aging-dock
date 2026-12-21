<!-- task_key=pk_cmax_audit:rock2_CHEMBL4297598 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: Linrodostat -> ROCK2 (`rock2_CHEMBL4297598`)

## Verdict: `PK_SAFETY_BLOCK`

## 1. Dosing, Bioavailability (%F), and Human Exposure
- **Clinical Dosing Regimen**: Tested orally at `25–400 mg` QD (`100` or `200 mg` QD expansion; `MTD = 200 mg` QD with nivolumab, `PMID:39670852`) and `25–100 mg` QD (`RP2D = 50 mg` QD with radiation + nivolumab in glioblastoma, `PMID:42189896` / `NCT04047706`).
- **PK & BBB Context**: Phase 1/2 PK/PD (`n=590`, `PMID:39670852`) showed exposures exceeded predicted therapeutic IDO1 target concentrations starting at `50 mg` QD and reduced kynurenine. Phase 1 `[13C]`-IV microdose bioavailability (`NCT03374228`), food-effect (`NCT03312426`), and CYP DDI (`NCT03346837`) trials completed without posted numeric `%F`, `Cmax`, or `fu` in retrieved EuropePMC/CT.gov records. Lipophilicity (`ALogP 6.58`, `PSA 41.99 Å²`) favors high protein binding and passive CNS entry (evaluated in GBM `PMID:42189896`).

## 2. ChEMBL Properties, Potency, and Safety Blockers
- **ChEMBL (`CHEMBL4297598`)**: `max_phase=3.0`, `first_approval=None`, `MW 410.92`, `ALogP 6.58`, `PSA 41.99`, `1` Ro5 violation, `QED 0.53`; OpenFDA `404`.
- **Targets vs. ROCK2**: Potent **IDO1** (`CHEMBL4685`) inhibitor (`IC50 = 0.5–1.7 nM`, pChEMBL `8.77–9.30`). Zero experimental `ROCK2` bioactivity (`total_acts=2`); docking `-10.28 kcal/mol`.
- **Safety Flags**:
  1. **Hepatotoxicity DLTs**: Grade 3 transaminase elevations occurred as DLTs in `2` patients at `50 mg` and `3` patients at `100 mg` daily (`PMID:42189896`).
  2. **Severe Combination Toxicity**: Grade 3/4 AEs occurred in `50.1%–63.4%` of patients in Phase 1/2 immunotherapy combinations, with immune-related DLTs (`PMID:39670852`).
  3. **Off-Target Mitochondrial & Tumor Risks**: Directly inhibits mitochondrial respiratory Complex I / OXPHOS (`PMID:40550880`) and stabilizes non-enzymatic pro-tumorigenic IDO1 protein in tumor cells (`PMID:41262240`).

## 3. ClinicalTrials.gov & Audit Rationale
- **Trials**: `25` registered oncology/PK trials (`NCT03661320` Phase 3 bladder `n=855`; `NCT03329846` Phase 3 melanoma `hasRes=True`; `NCT02750514` terminated NSCLC `hasRes=True`; `NCT03417037` withdrawn); `0` aging trials.
- **Conclusion**: Grade 3 hepatotoxicity DLTs at `50–100 mg`, mitochondrial Complex I inhibition, and sub-nM IDO1 immunomodulation enforce `PK_SAFETY_BLOCK`.