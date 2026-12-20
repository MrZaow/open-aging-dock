<!-- task_key=pk_cmax_audit:rock2_BROAD_01532 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: Droperidol -> ROCK2 (`rock2_BROAD_01532`)

## Verdict: `PK_SAFETY_BLOCK`

## 1. Dosing, Route of Administration, and Human Plasma PK
- **Clinical Dosing Regimen**: Parenteral-only butyrophenone (`oral=false`, `parenteral=true` in ChEMBL; IV/IM only in OpenFDA): FDA max initial dose `2.5 mg` IM or slow IV (additional `1.25 mg` increments) with routine ECG monitoring (OpenFDA); `1 mg` IV for PONV (`PMID:42603901`) and `5–10 mg` IM/IV in ED acute agitation (`PMID:27530285`, `PMID:24168079`).
- **Human PK Parameters**:
  - **IV (`150 µg/kg` [`PMID:3963455`]; `5–15 mg` [`PMID:3179149`])**: Tri-exponential disposition with **`t1/2β = 103.8–127 min`** (`1.7–2.1 h`), `CL = 14.1 mL/min/kg` (`732 mL/min`), `Vdβ = 2.04 L/kg` (`Vdss = 103 L`); linear across `5–15 mg`.
  - **IM (`5–10 mg`, `PMID:27530285`)**: Rapid absorption (`ka = 10 h⁻¹`, `t1/2 abs = 5 min`), `CL = 41.9 L/h`, `t1/2α = 0.32 h`, `t1/2β = 3.0 h`; maintains plasma concentrations `≥5 µg/L` (`13.2 nM` at MW `379.44`) for `5–7 h` (`10 h` if `10 mg + 10 mg`).
  - **%F & Protein Binding**: Not orally dosed (`intranasal` reduced `%F` modeled in `PMID:30574300`); quantitative human `%F` and `fu` were absent from retrieved EuropePMC/OpenFDA text.
- **BBB Penetration**: Rapid CNS penetration (`ALogP 3.68`, `PSA 58.10 Å²`, `HBD 1`), producing marked tranquilization/sedation within `3–10 min` (`2–12 h` CNS alertness impairment, OpenFDA; coma case reported in `PMID:39137114`).

## 2. ChEMBL Properties, Potency, and Safety Blockers
- **ChEMBL (`CHEMBL1108`)**: Phase `4`, `oral=false`, `parenteral=true`, **`black_box_warning=1`**, **`withdrawn_flag=true`** (`Indonesia, 2001`, serious cardiac adverse effects), first approved `1970`, `MW 379.44`, `ALogP 3.68`, `PSA 58.10`, `0` Ro5 violations, `QED 0.66`.
- **Potency vs. ROCK2**: Sub-nanomolar antagonist at **α1A-adrenergic** (`Ki = 0.669 nM`), **5-HT2A** (`Ki = 0.738 nM`), **D2** (`Ki = 0.802 nM`), and **D3** (`Ki = 0.939 nM`) receptors, and potent **KCNH2 (`hERG`) blocker (`IC50 = 32.2–32.4 nM`, `pChEMBL = 7.49`)**. Zero `ROCK2` bioactivity in ChEMBL (`743` records); docking `-9.861 kcal/mol` (`md_verdict: null`).
- **Safety Blockers**: **FDA Boxed Warning for fatal QT prolongation and Torsades de Pointes** even at or below recommended doses in patients without risk factors (OpenFDA; `4/46` patients had abnormal Holter QT `>500 ms` at `10–20 mg` in `PMID:24168079`; `PMID:42719802`, `PMID:11691681`), plus hypotension, extrapyramidal symptoms, and neuroleptic malignant syndrome.

## 3. ClinicalTrials.gov & Audit Rationale
- **Trials**: `42` total trials (`3` in aging/elderly postoperative delirium queries: `NCT00702442`, `NCT05068180` unknown, `NCT05401058` terminated); zero ROCK2 endpoints.
- **Conclusion**: Parenteral-only administration, FDA Boxed Warning for fatal QT/TdP, `32.2 nM` hERG block, and sub-nM D2/α1A sedation mandate `PK_SAFETY_BLOCK`.