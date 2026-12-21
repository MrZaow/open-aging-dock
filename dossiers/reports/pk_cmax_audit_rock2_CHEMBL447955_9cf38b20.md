<!-- task_key=pk_cmax_audit:rock2_CHEMBL447955 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: Serlopitant -> ROCK2 (`rock2_CHEMBL447955`)

## Verdict: `PK_LOW_EXPOSURE`

## 1. Dosing, Exposure Gaps, and BBB Profile
- **Clinical Dosing Regimen (`CTGov`)**: Evaluated across `14` trials (`NCT03546816` Phase 3 `n=285`; `NCT02196324` Phase 2 `n=128`; `NCT03282591` Phase 2 `n=185`; `NCT02654483` `n=14`; `NCT00290563` `n=557`; `NCT00835718` `n=162` terminated). Oral regimen is **`5 mg QD`** at bedtime (following a **`15 mg` 3-tablet oral loading dose** on Day 1 in `NCT02196324` and `NCT03282591`) for `8–12` weeks. **OpenFDA returned 404** (unapproved).
- **Human Plasma PK (`Cmax`, `%F`, `fu`)**: Neither the retrieved EuropePMC abstracts nor the `3` ClinicalTrials.gov records with posted results (`NCT02196324`, `NCT03282591`, `NCT02654483`) report quantitative human `Cmax`, `%F`, `fu`, or `t1/2`. High lipophilicity (**`ALogP = 7.68`**, `MW = 555.53`, `2` Ro5 violations) and the low `5 mg/day` oral clinical dose designed for picomolar GPCR blockade imply very low systemic unbound concentrations.
- **BBB Penetration**: Low polar surface area (`PSA = 29.54 Å²`, `HBD = 0`, `HBA = 3`) supports CNS permeability (consistent with central alcohol-dependence trial `NCT00835718` and cough/pruritus neurokinin-1 blockade), but quantitative human CSF/brain PET occupancy values were not retrieved.

## 2. ChEMBL Properties, Potency, and Safety
- **ChEMBL (`CHEMBL447955`)**: `max_phase = 3.0`, `black_box_warning = 0`, `withdrawn_flag = false`, `QED = 0.35`. Potent **Substance-P / NK1 receptor (`CHEMBL249`) antagonist (`IC50 = 0.06 nM`, `pChEMBL = 10.22`)**, with `40×` selectivity over NK2 (`CHEMBL2327 Ki = 2.4 nM`) and NK3 (`CHEMBL4429 Ki = 2.4 nM`). Zero `ROCK2` bioactivity (`12` total records) and zero `hERG` data; docking `-9.88 kcal/mol`.
- **Safety & Clinical Efficacy (`NCT02196324`, `NCT03282591`, `PMID:42907675`)**: Generally well tolerated: in `NCT02196324` (`5 mg QD x 8w`), SAEs were `3/64` (`4.7%`) vs `2/63` (`3.2%`) placebo (`0` deaths), with higher nasopharyngitis (`11/64` vs `2/63`; `RR = 5.41` in `PMID:42907675`) and diarrhea (`7/64` vs `3/63`). In `NCT03282591` (`5 mg QD x 84d`), SAEs were `3/92` vs `3/92` placebo (`1` sepsis death). Network meta-analyses show modest antipruritic/cough effects compared with biologics (`PMID:40551532`, `42889769`).

## 3. Audit Conclusion
- Picomolar `0.06 nM` NK1R primary potency, `5 mg/day` oral dosing, extreme lipophilicity (`ALogP 7.68`), and absence of verified human `Cmax`/`%F`/`fu` establish `PK_LOW_EXPOSURE`.