<!-- task_key=pk_cmax_audit:ephx2_BROAD_01170 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: Clofazimine -> sEH/EPHX2 (`ephx2_BROAD_01170`)

## Verdict: `PK_SAFETY_BLOCK`

## 1. Dosing, Oral Bioavailability (%F), and Human Plasma Exposure
- **Clinical Dosing Regimen**: `100 mg` orally once daily with meals (leprosy/NTM-PD; OpenFDA `Lamprene`, PMID:42414984) up to `200–300 mg/day` for erythema nodosum leprosum.
- **Bioavailability (%F) & Tissue Accumulation**: Oral absorption ranges **`45%–62%`** in leprosy patients (`Tmax = 8 h` fed vs `12 h` fasted; OpenFDA). Extreme lipophilicity (`ALogP 7.49`) drives massive reticuloendothelial/adipose sequestration, with mean `t1/2 ≈ 25 days` (`6.5–160 days`, OpenFDA) and median **`2.5 years` persistence** after 9 months of therapy (`endTB`/`endTB-Q` sub-study).
- **Total & Unbound Plasma Cmax**: Average steady-state serum concentrations are **`0.7 µg/mL` (`1.48 µM` at MW `473.41`) at `100 mg/day`** and **`1.0 µg/mL` (`2.11 µM`) at `300 mg/day`** (OpenFDA). Bound primarily to serum α/β-lipoproteins (negligible albumin binding). In `27` pulmonary TB patients (PMID:41118340), CSF exposure was **`0.13%` of plasma** (`equilibration t1/2 = 55.4 h`), reflecting `fu ≈ 0.0013` and **unbound plasma/CSF concentrations of only `~1.9–2.7 nM`**.
- **BBB Penetration**: `PSA 42.21 Å²`, `ALogP 7.49`; minimal CSF partitioning (`0.13%`, PMID:41118340), though brain tissue uptake occurs in mouse TB meningitis (PMID:41729737).

## 2. ChEMBL Properties, Potency, and Safety Warnings
- **ChEMBL (`CHEMBL1292`)**: Phase `4`, `oral=true`, `black_box_warning=0`, `withdrawn_flag=false`, first approved `1986`, `MW 473.41`, `ALogP 7.49`, `PSA 42.21`, `1` Ro5 violation, low `QED 0.27`.
- **Potency vs. EPHX2**: Annotated DNA inhibitor (`ABCB1 IC50 = 600–1,100 nM`, `pChEMBL = 5.96–6.22`). Zero experimental `EPHX2` activity in ChEMBL (`40` records); docking `-11.237 kcal/mol` (`STABLE_BINDER`, `RMSD 1.09 Å`).
- **Safety Blockers**: OpenFDA Warnings & Precautions highlight **crystalline enteropathy / fatal abdominal obstruction**, **QT prolongation** (`+0.042 ms per 1 µg/L` QTcF slope, PMID:42590848), and **skin/body-fluid discoloration** (`38.3%` hyperpigmentation/ichthyosis, `52.1%` GI complaints, and `20%` premature discontinuation across `102` NTM patients in PMID:42414984; grade 3 DILI in PMID:42590848). Also inhibits `CYP2C8`, `CYP2D6`, and `CYP3A4/5` (OpenFDA).

## 3. ClinicalTrials.gov & Audit Rationale
- **Trials**: `62` total (`5` aging/NTM-TB queries: `NCT04518228`, `NCT04310930`, `NCT06649721`, `NCT07485010`, `NCT07126639`); zero EPHX2 or longevity trials.
- **Conclusion**: Tissue crystal enteropathy, QTc prolongation, multi-year retention, skin discoloration, and `~2–3 nM` unbound exposure enforce `PK_SAFETY_BLOCK`.