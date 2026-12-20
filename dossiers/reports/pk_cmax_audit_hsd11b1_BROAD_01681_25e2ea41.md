<!-- task_key=pk_cmax_audit:hsd11b1_BROAD_01681 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: Estradiol Cypionate -> 11β-HSD1 (`hsd11b1_BROAD_01681`)

## Verdict: `PK_SAFETY_BLOCK`

## 1. Dosing, Bioavailability (%F), and Human Plasma Exposure
- **Clinical Regimen (OpenFDA `Depo-Estradiol` + EPMC)**: **Intramuscular (`IM`) depot injection only** (slow oily absorption over several weeks, hydrolyzed in vivo to 17β-estradiol; oral `%F` is not applicable, and non-oral routes bypass gut first-pass while undergoing hepatic uptake/enterohepatic recycling, OpenFDA). Modern retrospective cohorts report median injectable dosing of **`4.0 mg/7 days`** (`IQR 3.0–5.0 mg`, PMID:39797602) or `3.7–4.3 mg/week` (PMID:40170698), whereas legacy `5–30 mg q2w` guidelines cause supraphysiologic spikes (PMID:39735380).
- **Total & Unbound Plasma Exposure**: Therapeutic serum estradiol concentrations on IM/SC estradiol cypionate are **`100–300 pg/mL`** (`0.37–1.10 nM` for E2 MW `272.38`, PMID:40959408, PMID:39797602), averaging `248 pg/mL` (`0.91 nM`, PMID:40170698; supraphysiologic `>200–427 pg/mL` = `>0.73–1.57 nM`). Circulating estradiol is **`~98%` bound** to SHBG and albumin (OpenFDA), yielding **picomolar unbound estradiol (`~7–31 pM`)** and negligible intact ester in circulation.
- **BBB Penetration**: Lipophilic (`ALogP 6.13`, `PSA 46.53 Å²`), allowing passive membrane/BBB entry of released E2, though quantitative human CSF PK was not retrieved.

## 2. ChEMBL Properties, Potency, and Safety Blockers
- **ChEMBL (`CHEMBL1200973`)**: Phase `4` (first approved `1979`), `oral=false`, `parenteral=true`, **`black_box_warning=1`** (`4` US BBW classes: vascular, neuro, cardio, carcinogenicity), `withdrawn_flag=false`, `MW 396.57`, `ALogP 6.13`, `PSA 46.53`, `1` Ro5 violation, `QED 0.62`.
- **Targets vs. 11β-HSD1**: **Estrogen receptor alpha (`CHEMBL206`)** agonist (`AC50 = 378.9 nM` for ester in ChEMBL; sub-nM for free E2) with weak AR/PR cross-reactivity (`742–1,649 nM`). **Zero experimental `HSD11B1` bioactivity** in ChEMBL (`151` records; `7` at `pChEMBL >= 5`); docking `-10.828 kcal/mol` (`STABLE_BINDER`, RMSD `1.661 Å`).
- **Safety Blockers (OpenFDA + EPMC)**: **FDA Black Box Warning** for **endometrial cancer, invasive breast cancer, myocardial infarction, stroke, DVT/pulmonary embolism, and probable dementia** (WHI trial in OpenFDA; `1.4%` VTE incidence in E-GAHT cohort, PMID:42279026).

## 3. ClinicalTrials.gov & Audit Rationale
- **Trials**: `1,978` estradiol trials (`NCT06726148`, `NCT02256540`, `NCT07958743`), `280` aging/menopause/endothelial trials (`NCT02256540`); zero `HSD11B1` trials.
- **Conclusion**: IM-only ester hydrolysis, picomolar unbound E2 (`~7–31 pM`), and multi-system FDA Black Box Warnings enforce `PK_SAFETY_BLOCK`.