<!-- task_key=pk_cmax_audit:rock2_CHEMBL6068426 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: Delocamten (BMS-986435 / MYK-224) -> ROCK2 (`rock2_CHEMBL6068426`)

## Verdict: `PK_LOW_EXPOSURE`

## 1. Clinical Development Status & Human PK Gaps
- **Clinical Trials (`ClinicalTrials.gov`)**: Investigational structural analog of mavacamten (`BMS-986435` / `MYK-224`, PubChem CID `146586175`; OpenFDA `not_found_or_404`) evaluated in **`9` Phase 1/2 trials** (`0` aging-filtered): healthy volunteer SAD/MAD (`NCT05405543`, `NCT06476821`), itraconazole/verapamil DDI (`NCT05304533`), relative bioavailability (`NCT06577259`), ADME (`NCT05686096`), and Phase 2 `AURORA-HFpEF` (`NCT06122779`, active/not recruiting). However, **none of the `9` trials have posted clinical results (`hasResults=False`) or specified numerical doses**.
- **Unpublished Human PK Parameters**: Literature (`PMID:40867543` / `PMC12383798`) notes only that `MYK-224` was designed with a shorter half-life than mavacamten (`t1/2 = 6–9` days) for dosing flexibility and that *"detailed preclinical data remain limited"*, while the `MERCUTIO` trial in obstructive HCM was terminated for business-related reasons. **Human clinical dose, `%F`, total and unbound `Cmax`, `t1/2`, `fu`, and CSF/BBB PK are completely unpublished**.
- **Physicochemical Profile**: `MW = 377.39`, `ALogP = 2.38`, `PSA = 76.12 Å²`, `HBD = 2`, `HBA = 5`, `0` Ro5 violations, `QED = 0.84`.

## 2. ChEMBL Properties, Potency, and Class Safety Considerations
- **ChEMBL (`CHEMBL6068426`)**: `max_phase=2.0`, `oral=false` (unflagged investigational oral), `black_box_warning=0`, `withdrawn_flag=false`, **`0` experimental bioactivity records** (`0` `ROCK2`, `0` `hERG`), `0` drug warnings (docking `-9.951 kcal/mol`, `md_verdict: null`).
- **Class Mechanism Caveat**: As a **cardiac myosin inhibitor (CMI)** (`PMID:40867543`, `PMID:41127363`), the pharmacological class induces dose-dependent negative inotropy (reductions in LVEF requiring echocardiography-guided titration, e.g., `10%` interruption rate for `LVEF < 50%` or `>20%` decline with mavacamten in `PMID:39347697`), which further constrains non-cardiac chronic repurposing.

## 3. Audit Conclusion
- Because human dosing, `%F`, `Cmax`, `t1/2`, `fu`, and ROCK2 bioactivity are completely unpublished (`0` posted trial results, `0` ChEMBL records), human ROCK2 exposure cannot be verified (`PK_LOW_EXPOSURE`).