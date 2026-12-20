<!-- task_key=pk_cmax_audit:rock2_BROAD_03242 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: Paliperidone -> ROCK2 (`rock2_BROAD_03242`)

## Verdict: `PK_SAFETY_BLOCK`

## 1. Dosing, Oral Bioavailability (%F), and Human Plasma Exposure
- **Clinical Dosing Regimen**: Oral OROS extended-release **`6 mg` once daily** (`3–12 mg/day` range; `Invega`, OpenFDA; also IM palmitate `Invega Sustenna` `39–234 mg/month`).
- **Bioavailability (%F) & Clearance**: Absolute oral **`%F = 28%`** (`Tmax = 24 h`, `t1/2 = 23 h`, `Vd = 487 L` [oral] / `391 L` [IM]; high-fat meal raises `Cmax` `60%` and `AUC` `54%`; `59%` excreted unchanged in urine with minimal CYP2D6/3A4 metabolism; OpenFDA).
- **Total & Unbound Plasma Exposure**: OpenFDA `Invega Sustenna` initiation (`234/156 mg` IM) matches `6–12 mg` oral ER exposure (`34.7–47.8 ng/mL` average = `81.4–112.1 nM` at MW `426.49 g/mol`, PMID:22455454; `12 mg` ER matches `4 mg/day` risperidone active moiety `~40–60 ng/mL`, PMID:19825908). With **`74%` plasma protein binding (`fu = 0.26`; OpenFDA)**, steady-state **unbound exposure is `~21–29 nM`** (up to `~37 nM` at `12 mg`).
- **BBB / Brain Efflux**: `ALogP 3.08`, `PSA 84.39 Å²`; strong **P-gp (`ABCB1`) efflux substrate** (`B/P` `6.6–17×` higher in P-gp KO mice, PMID:15502009; `4-fold` regional efflux difference and unbound plasma `6–14×` higher than brain ISF, PMID:19116265, PMID:26809840).

## 2. ChEMBL Properties, Potency, and Safety Warnings
- **ChEMBL (`CHEMBL1621`)**: Phase `4`, `oral=true`, **`black_box_warning=1`**, `withdrawn_flag=false`, first approved `2006`, `MW 426.49`, `ALogP 3.08`, `PSA 84.39`, `0` Ro5 violations, `QED 0.69`.
- **Targets vs. ROCK2**: Potent **5-HT2A (`Ki = 0.83 nM`), D2 (`Ki = 1.6 nM`), and α2C/α2B (`Ki = 2.7–4.0 nM`)** antagonist. **Zero** experimental `ROCK2` (`CHEMBL2973`) bioactivity across `282` ChEMBL records; docking `-10.25 kcal/mol` (`md_verdict: null`).
- **FDA Black Box Warning & Safety (OpenFDA)**: Explicit **Boxed Warning for increased mortality in elderly patients with dementia-related psychosis**, plus **cerebrovascular adverse reactions/stroke**, **QT prolongation**, **neuroleptic malignant syndrome**, **tardive dyskinesia**, **acute hyperglycemia/metabolic syndrome** (PMID:36328503), **hyperprolactinemia**, **GI obstruction**, **orthostatic hypotension**, and **leukopenia/neutropenia**.

## 3. ClinicalTrials.gov & Audit Conclusion
- `217` trials (`8` aging/dementia queries, e.g. `NCT02374567` terminated), all psychiatric. Elderly mortality Black Box Warning, QT/stroke/metabolic risks, P-gp efflux, and zero `ROCK2` potency compel `PK_SAFETY_BLOCK`.