<!-- task_key=pk_cmax_audit:rock2_CHEMBL3670800 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: Lazucirnon (AKST4290 / ALK4290 / BI 144807) -> ROCK2 (`rock2_CHEMBL3670800`)

## Verdict: `PK_SAFETY_BLOCK`

## 1. Dosing, PK Gaps, and Peripheral Mode of Action
- **Clinical Dosing Regimen**: Oral CCR3 antagonist (`AKST4290`, `ALK4290`, `BI 144807`; OpenFDA `not_found_or_404`) administered at **`400 mg` twice daily** (`800 mg/day`) in wet AMD (`NCT03558061`, `NCT03558074`, `PMID:35537111`), Parkinson's disease (`NCT04369430`), bullous pemphigoid (`NCT04499235`), and diabetic retinopathy (`NCT05038020`), and up to **`800 mg BID` (`1,600 mg/day`)** + aflibercept in `NCT04331730` (`36` weeks).
- **Human PK Gaps**: Despite `11` Phase 1/2 CT.gov trials (including BA/ketoconazole DDI `NCT01707940` and MRD `NCT01651598`), **quantitative human `Cmax`, `AUC`, `%F`, `t1/2`, and plasma protein binding (`fu`) are unpublished** in EuropePMC and CT.gov posted results (`MW = 512.05`, `ALogP = 3.65`, `PSA = 85.85 Å²`, `1` Ro5 violation, `QED = 0.64`).
- **BBB Penetration**: `PMID:36934154` notes pro-cognitive mouse effects of CCR3 inhibition act via peripheral CCR3-expressing T cells rather than direct CNS-resident cell entry; no human CSF PK exists.

## 2. ChEMBL Properties, Potency, and Safety Blockers
- **ChEMBL (`CHEMBL3670800`)**: `max_phase=2.0`, `oral=false`, `black_box_warning=0`, `withdrawn_flag=false`.
- **Targets vs. ROCK2**: Potent **C-C chemokine receptor type 3 (`CCR3`, `CHEMBL3473`) antagonist (`Ki = 3.2 nM`, `pChEMBL = 8.49`)**. Zero `ROCK2` or `hERG` bioactivity across `7` ChEMBL records (docking `-9.933 kcal/mol`).
- **Safety Blockers (CT.gov Posted Results & Trial Termination)**:
  - **`NCT05038020` (CAPRI) was TERMINATED** explicitly: *"Study terminated due to safety findings in other AKST4290 studies."*
  - **`NCT04369430` (Parkinson's, `400 mg BID` x12w, `n=52` vs `55` placebo)**: **`1/52` sudden cardiac death** on AKST4290 (`0/55` placebo), `1/52` severe TEAE (`0/55` placebo), and failed motor primary endpoint (`-4.210` vs `-5.114` placebo).
  - **`NCT04331730` (nAMD, `36w`)**: `800 mg BID` (`1,600 mg/d`) had **`1/35` death**, `3/35` SAEs, **`9/35` severe TEAEs** (`vs 1/36` placebo), and `2/35` ALT increased; `400 mg BID` (`800 mg/d`) had `3/36` SAEs including **left ventricular failure (`1/36`) and supraventricular tachycardia (`1/36`)**, plus **`ECG QT prolonged` in `5/36` (`800 mg/d`) and `3/35` (`1,600 mg/d`)** (`vs 3/36` placebo) and worse visual acuity (`+6.7`/`+10.4` vs `+13.7` placebo letters).

## 3. Audit Conclusion
- Safety-driven clinical termination (`NCT05038020`), sudden cardiac death, LV failure/SVT/QT prolongation signals, failed efficacy, and unpublished `Cmax`/`%F`/`fu` require `PK_SAFETY_BLOCK`.