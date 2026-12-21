<!-- task_key=pk_cmax_audit:rock2_CHEMBL3818247 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: Dalmelitinib -> ROCK2 (`rock2_CHEMBL3818247`)

## Verdict: `PK_SAFETY_BLOCK`

## 1. Dosing, Human Plasma PK, and CNS Profile
- **Clinical Dosing Regimen (`PMID:36846572`, `NCT06110663`)**: Oral selective c-MET inhibitor (`HS-10241`, `7` CTGov trials). Evaluated at `100–600 mg QD` and `200–300 mg BID` in Phase 1 (`NCT02759640`, `n=27`, **MTD = `400 mg QD`**; maximal safe BID dose `300 mg BID`), and dosed at **`300 mg PO BID`** (with aumolertinib `110 mg QD`) in Phase 3 NSCLC (`NCT06110663`, `n=314`, `PMID:42928710`). **OpenFDA returned 404**.
- **Verified Human Exposure (`PMID:36846572`)**: At the **`400 mg QD` MTD**, steady-state **`Css,max = 5,076 ng/mL`** (**`11.00 µM` total** at MW `461.48`) and **`AUCss = 39,998 h·ng/mL`**. Absolute `%F`, `PPB`/`fu`, `t1/2`, and CSF/BBB metrics were not printed in the retrieved abstracts (`ALogP 3.32`, `PSA 90.44 Å²`, `HBD 0`, `0` Ro5 violations).

## 2. ChEMBL Properties, Potency, and Safety Blockers
- **ChEMBL (`CHEMBL3818247`)**: `max_phase = 2.0` (Phase 3 in `NCT06110663`), `black_box_warning = 0`, `withdrawn_flag = false`, `QED = 0.41`. Picomolar **c-MET (`CHEMBL3717`) inhibitor (`IC50 = 0.7 nM`, `pChEMBL = 9.15`)** with potent oncology cell cytotoxicity (`SNU5 IC50 = 2.0 nM`, `MHCC97H/MKN45 IC50 = 6.0 nM`, `NCI-H1993 IC50 = 14.0 nM`; `73` ChEMBL records). Zero `ROCK2` bioactivity and zero `hERG` data; docking `-11.178 kcal/mol`.
- **Safety Blockers (`PMID:36846572`, `PMID:42928710`)**: In Phase 1 (`n=27`), **`3` DLTs occurred at `600 mg QD`**; most frequent TEAEs were nausea (`48.1%`), fatigue (`37.0%`), and anemia (`33.3%`). In the randomized Phase 3 trial (`NCT06110663`, `n=156` dalmelitinib + aumolertinib vs `158` chemo), **Grade ≥3 TEAEs occurred in `50.0%`** of patients, with **elevated hepatic laboratory abnormalities** compared with platinum chemotherapy (hepatic-impairment PK study `NCT06823245` also initiated).

## 3. Audit Conclusion
- Despite high `11.0 µM` total `Css,max` at `400 mg QD`, `50.0%` Grade ≥3 TEAEs, hepatotoxicity signals, `600 mg` DLTs, and `0.7 nM` c-MET / `2 nM` cytotoxic potency mandate `PK_SAFETY_BLOCK`.