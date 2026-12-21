<!-- task_key=pk_cmax_audit:rock2_CHEMBL6068020 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: Linustedastat -> ROCK2 (`rock2_CHEMBL6068020`)

## Verdict: `PK_SAFETY_BLOCK`

## 1. Dosing, Bioavailability (%F), and Human Exposure
- **Clinical Dosing Regimen**: Evaluated orally as `FOR-6219` / `OG-6219` in Phase 1 SAD (`2–175 mg`) and MAD (`50 mg` QD, `75/150 mg` BID; `NCT03709420`, `n=87`), a `150 mg` capsule/tablet relative bioavailability and food-effect study (`NCT04686669`, `n=12`), and Phase 2a/b ELENA (`50, 100, 150 mg` BID ×12 weeks; `NCT05560646`, `n=354`, `PMID:42733850`).
- **PK & BBB Parameters**: Despite completed Phase 1 PK/rBA studies (`NCT03709420`, `NCT04686669`), exact numeric `%F`, plasma `Cmax`, `t1/2`, `fu`, and human CSF/BBB metrics were not posted on ClinicalTrials.gov or reported in the retrieved `PMID:42733850` abstract (OpenFDA `404`). Lipophilicity (`ALogP 5.69`, `PSA 74.58 Å²`) predicts high plasma protein binding.

## 2. ChEMBL Properties, Mechanism, and Safety Blockers
- **ChEMBL (`CHEMBL6068020`)**: `max_phase=2.0`, `MW 453.53`, `ALogP 5.69`, `PSA 74.58`, `HBA 4`, `HBD 2`, `1` Ro5 violation, `QED 0.46`, `0` ChEMBL bioactivity records (zero ROCK2 validation; docking `-11.292 kcal/mol`).
- **Mechanism**: Oral selective **17β-hydroxysteroid dehydrogenase type 1 (`HSD17B1`)** inhibitor blocking local estradiol synthesis (`PMID:42733850`).
- **Safety & Efficacy Blockers (`PMID:42733850`, `NCT05560646`)**:
  1. **Methemoglobinemia Signal**: A **dose-related trend of methemoglobinemia** was observed in the `12-week` Phase 2a/b trial (`50–150 mg` BID).
  2. **Systemic Endocrine Perturbation & Futility**: Statistically significant alterations in serum estrogens occurred at Visits 5 and 7 alongside complete clinical futility (`p > 0.05` vs placebo across all pain endpoints; TEAE-driven discontinuations `5.6%` at `150 mg` BID vs `3.4%` placebo).

## 3. ClinicalTrials.gov & Audit Rationale
- **Trials**: `3` completed Phase 1/2 trials (`NCT03709420`, `NCT04686669`, `NCT05560646`); `0` aging trials.
- **Conclusion**: Dose-dependent methemoglobinemia, systemic estrogen perturbation, unquantified `Cmax`/`fu`, and zero ROCK2 data enforce `PK_SAFETY_BLOCK`.