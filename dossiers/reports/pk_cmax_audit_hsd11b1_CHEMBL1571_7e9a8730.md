<!-- task_key=pk_cmax_audit:hsd11b1_CHEMBL1571 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: Testolactone -> 11β-HSD1 (`hsd11b1_CHEMBL1571`)

## Verdict: `PK_SAFETY_BLOCK`

## 1. Dosing, Oral Bioavailability (%F), and Human Plasma Exposure
- **Regulatory/Market Status**: First approved in `1969` (`CHEMBL1571`), **discontinued on the US market** (`OpenFDA` drug label query returned `HTTP 404 Not Found` for `testolactone`).
- **Clinical Oral Regimen**: High-dose oral regimens of `250 mg QID` (`1,000 mg/day`; PMID:8126146, PMID:14506617, PMID:2294373), `50–100 mg BID` (`100–200 mg/day` for male infertility; PMID:11176482, PMID:11792932), or `40 mg/kg/day` in pediatric McCune-Albright syndrome (PMID:8370686, PMID:9506727).
- **PK Parameters (%F, Cmax, Protein Binding)**: Quantitative human `%F`, steady-state `Cmax`, and plasma protein binding `%` are absent from modern EuropePMC literature; a 1983 HPLC method established a `20 ng/mL` (`66.6 nM`) detection limit for testolactone and its reduced metabolite `4,5-dihydrotestolactone` (PMID:6643639; confirmed alongside `1,2,4,5-tetrahydrotestolactone` in PMID:32096703), while single-dose RIA cross-reactivity peaked at `1–2 h` and cleared by `24 h` (PMID:9506727).
- **BBB Penetration**: Moderate lipophilicity (`ALogP 3.59`, `PSA 43.37 Å²`, `MW 300.40`) favors passive BBB permeability, though direct human CSF PK data are unavailable.

## 2. ChEMBL Properties, Potency, and Safety Warnings
- **ChEMBL (`CHEMBL1571`)**: Phase `4`, `oral=true`, `parenteral=true`, `black_box_warning=0`, `withdrawn_flag=false`, `MW 300.40`, `ALogP 3.59`, `PSA 43.37`, `0` Ro5 violations, `QED 0.64`.
- **Mechanism & Target Gap**: Annotated irreversible **Cytochrome P450 19A1 (aromatase)** inhibitor (`CHEMBL1978`, `Ki = 35,000 nM` [`35 µM`], `pChEMBL = 4.46`, `kinact = 0.00036 s-1`). Zero experimental `HSD11B1` bioactivity in ChEMBL (`154` total records); only computational docking (`-10.907 kcal/mol`, `MARGINAL_BINDER`; in silico mention in PMID:37255841).
- **Safety / Endocrine Disruption**: At clinical `1 g/day` dosing, testolactone causes profound systemic endocrine disruption—suppressing estradiol while elevating LH, testosterone, and androstenedione (PMID:14506617), lowering HDL-C (`1.18 to 0.89 mmol/L` with exogenous testosterone, `+55%` hepatic triglyceride lipase; PMID:2294373), and interfering with clinical steroid immunoassays (PMID:9506727).

## 3. ClinicalTrials.gov & Audit Rationale
- **Trials**: Only `4` completed trials (`NCT01065220` Phase 4, `NCT00001181` Phase 2, `NCT00001521` Phase 3, `NCT00001202` Phase 2), all endocrine/pediatric/puberty studies; zero aging trials.
- **Conclusion**: Discontinued market status, high-dose (`1 g/day`) irreversible CYP19A1 inhibition causing systemic estrogen depletion and dyslipidemia, and unvalidated `MARGINAL_BINDER` 11β-HSD1 potency constitute a clear `PK_SAFETY_BLOCK`.