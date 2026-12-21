<!-- task_key=pk_cmax_audit:rock2_CHEMBL5095244 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: Safimaltib -> ROCK2 (`rock2_CHEMBL5095244`)

## Verdict: `PK_SAFETY_BLOCK`

## 1. Clinical Dosing, Trial Landscape, and PK Gaps
- **Clinical Dosing Regimen (`NCT03900598`, `PMID:42814116`)**: Oral selective allosteric MALT1 protease inhibitor (`JNJ-67856633`, `4` Phase 1 oncology trials: `NCT03900598` `n=226`, `NCT04876092` `n=45` with ibrutinib, `NCT04657224` `n=75`, `NCT06788509` rollover). **OpenFDA returned 404**. First-in-human `NCT03900598` (`n=226` r/r B-NHL/CLL) established the **RP2D at `300 mg PO QD`** (± loading dose).
- **Human PK & BBB**: Quantitative human `Cmax`, `%F`, `fu`, `t1/2`, and CSF/BBB metrics were not printed in the retrieved abstracts (`MW 467.33`, `ALogP 4.40`, `PSA 92.67 Å²`, `HBD 2`, `0` Ro5 violations).

## 2. ChEMBL Properties, Potency, and Safety Blockers
- **ChEMBL (`CHEMBL5095244`)**: `max_phase = 2.0`, `black_box_warning = 0`, `withdrawn_flag = false`, `QED = 0.44`. Potent **MALT1 (`CHEMBL3632452`) inhibitor (`IC50 = 74.0 nM`, `pChEMBL = 7.13`)** (`2` total records). Zero `ROCK2` bioactivity and zero `hERG` data; docking `-10.029 kcal/mol`.
- **Safety Blockers (`PMID:42814116`, `PMID:41783325`)**:
  - **Hematologic & Hepatic Toxicity (`PMID:42814116`, `n=226`)**: Most common AEs at clinical doses were **hyperbilirubinemia (`48.2%`; off-target related)**, **anemia (`36.7%`)**, **neutropenia (`31.4%`)**, and **thrombocytopenia (`27.4%`)**, requiring dose reductions to mitigate drug-related toxicities.
  - **Autoimmune Treg Disruption (`PMID:41783325`, `43041887`)**: Pharmacologic MALT1 inhibition impairs immunosuppressive regulatory T-cell (`Treg`) function, creating autoimmune toxicity risk (noted as a class safety liability across MALT1 programs).

## 3. Audit Conclusion
- High clinical incidence of hyperbilirubinemia (`48.2%`), multilineage cytopenias (`27–37%`), and MALT1-driven Treg autoimmune risk at the `300 mg QD` RP2D enforce `PK_SAFETY_BLOCK`.