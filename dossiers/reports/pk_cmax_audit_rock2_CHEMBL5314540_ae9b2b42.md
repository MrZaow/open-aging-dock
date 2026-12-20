<!-- task_key=pk_cmax_audit:rock2_CHEMBL5314540 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: Sontigidomide -> ROCK2 (`rock2_CHEMBL5314540`)

## Verdict: `PK_LOW_EXPOSURE`

## 1. Development Status and Human PK Gaps
- **Clinical Development & Gaps**: Unapproved Phase 2 oncology candidate (`CHEMBL5314540`, `max_phase=2.0`, ChEMBL `neoplasm` indication from INN list PL129). Returned **OpenFDA not found**, **`0` ClinicalTrials.gov registrations**, and **`0` EuropePMC publications**.
- **Zero Human PK & Physicochemical Liabilities**: **Human clinical dose, route, `%F`, `Cmax`, `t1/2`, `fu`, and CSF/BBB PK are completely unpublished.** Physicochemical properties (**`MW 513.47` [`1` Ro5 violation]**, `ALogP 2.54`, **`PSA 112.65 Å²`**, `HBD 2`, **`QED 0.35`**) indicate poor oral/passive membrane permeability and unfavorable CNS penetration (`PSA > 110 Å²`).

## 2. ChEMBL Properties, Potency, and Safety Profile
- **ChEMBL (`CHEMBL5314540`)**: `max_phase=2.0`, `oral=false`, `black_box_warning=0`, `withdrawn_flag=false`, `MW 513.47`, `ALogP 2.54`, `PSA 112.65`, `1` Ro5 violation, `QED 0.35`.
- **Targets vs. ROCK2**: **Zero experimental bioactivity records (`tot_act=0`)**, zero annotated mechanisms of action, and zero drug warnings in ChEMBL. Zero experimental `ROCK2` potency; docking `-10.386 kcal/mol` (`md_verdict: null`).
- **Structural Note**: Bears a glutarimide-isoindolinone (`-gidomide`) motif typical of oncology immunomodulatory/cereblon-binding scaffolds, though no experimental target or safety data are disclosed in ChEMBL, OpenFDA, ClinicalTrials.gov, or EuropePMC.

## 3. ClinicalTrials.gov & Audit Rationale
- **Trials**: `0` registered trials (`ct_all=0`, `ct_aging=0`); zero `ROCK2` endpoints.
- **Conclusion**: Complete absence of human dosing, PK (`Cmax`, `%F`, `t1/2`, `fu`), and clinical safety disclosures, combined with `MW > 500`, `PSA 112.65 Å²`, and `QED 0.35`, precludes confirming reachable `ROCK2` exposure (`PK_LOW_EXPOSURE`).