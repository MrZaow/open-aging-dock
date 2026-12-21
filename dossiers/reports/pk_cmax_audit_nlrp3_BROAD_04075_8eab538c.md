<!-- task_key=pk_cmax_audit:nlrp3_BROAD_04075 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: Sotrastaurin (AEB071) -> NLRP3 (`nlrp3_BROAD_04075`)

## Verdict: `PK_SAFETY_BLOCK`

## 1. Dosing, Oral Exposure, and Human Plasma PK
- **Clinical Dosing Regimen**: Tested orally at `50 mg` single dose (`PMID:19740395`), `200–300 mg BID` in transplant/psoriasis (`NCT01128335`, `PMID:18688284`), `450–1,400 mg/day` in uveal melanoma (`PMID:32029634`), and `150–400 mg BID` in combinations (`PMC10288853`, `PMC8583628`). OpenFDA label: not found.
- **Human Plasma Cmax & Clearance**:
  - `50 mg` single oral dose (`n=18` HVs, `PMID:19740395`): `Cmax = 285 ± 128 ng/mL` (`650 nM` at MW `438.49`), `AUC = 1,666 ± 808 ng·h/mL`, **`t1/2 = 5.9 ± 1.7 h`**. Strong **CYP3A4** substrate: ketoconazole increased `Cmax` `2.5×` (`678 ng/mL`) and `AUC` `4.6×` (`7,378 ng·h/mL`).
  - `150–400 mg BID` (`PMC10288853`, `PMC8583628`): `t1/2 = 5.1–5.7 h`, `Tmax = 1.0–2.6 h`, `Rac = 0.7–1.2`. Median Day 15 **`Cmax = 1,255–1,405 ng/mL` (`2.86–3.20 µM`)** at `150–200 mg BID` and **`3,950–4,090 ng/mL` (`9.01–9.33 µM` total)** at `300–400 mg BID` (`%F` and `fu` NR).
- **BBB Penetration**: Unquantified (`MW 438.49`, `ALogP 2.43`, `PSA 94.22 Å²`, `HBD 2`).

## 2. ChEMBL Properties, Potency, and Safety Blockers
- **ChEMBL (`CHEMBL565612`)**: `max_phase=2.0`, `black_box_warning=0`, `withdrawn_flag=false`, `Ro5=0`, `QED 0.48`.
- **Targets vs. NLRP3**: Pan-PKC inhibitor (**PKCθ `Ki = 0.631 nM`**, **PKCδ `IC50 = 1.3 nM`**, **PIM2 `Ki = 1.59 nM`**, **PKCβ `2.0 nM`**, **PKCα `2.1 nM`**, **PKCη/ε `6.1–6.2 nM`**, human T-cell IL-2/activation **`IC50 = 54 nM`**). Zero `NLRP3` bioactivity (`129` records); docking `-10.383 kcal/mol` (`MARGINAL_BINDER`, `RMSD 3.223 Å`).
- **Safety Blockers**:
  - **Cardiac QTcF prolongation**: In `PMC10288853`, **`3/38 (7.9%)`** had QTcF increase `>60 ms` and **`2/38 (5.3%)`** had new QTcF **`>500 ms`** (`NCT01594255` Thorough QTc study run at 300/900 mg).
  - **GI DLTs & Immunosuppression**: Cycle 1 GI DLTs at `≥700 mg/day` (`13%` in `PMID:32029634`); `94.7%` diarrhea, `78.9%` nausea, `71.1%` vomiting (`PMC10288853`), plus potent T-cell immunosuppression (`54 nM`) and CYP3A4 DDI risk (`4.6×` AUC increase).

## 3. ClinicalTrials.gov & Audit Rationale
- **Trials**: `21` trials (`NCT01128335`, `NCT00504543`, `NCT01430416`, `NCT01594255`; `NCT02285244` withdrawn); `0` aging/NLRP3 studies.
- **Conclusion**: QTcF prolongation (`>500 ms`), GI DLTs, CYP3A4 DDI, and `0.63 nM` pan-PKC immunosuppression mandate `PK_SAFETY_BLOCK`.