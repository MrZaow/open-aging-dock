<!-- task_key=pk_cmax_audit:nlrp3_BROAD_01541 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: Dutasteride -> NLRP3 (`nlrp3_BROAD_01541`)

## Verdict: `PK_LOW_EXPOSURE`

## 1. Dosing, Oral Bioavailability (%F), and Human Plasma Exposure
- **Clinical Dosing Regimen**: `0.5 mg` orally once daily with or without food for BPH (OpenFDA, PMID:41667130) or off-label/regional AGA (PMID:35920739).
- **Bioavailability (%F) & PK**: Absolute oral bioavailability **`~60%`** (range `40%–94%` in healthy subjects, `Tmax = 2–3 h`, `Vd = 300–500 L`; OpenFDA). Terminal elimination **`t1/2 ≈ 5 weeks`** at steady state (PMID:35920739, OpenFDA), with serum levels detectable (`>0.1 ng/mL`) for `4–6 months` post-discontinuation.
- **Total & Unbound Plasma Cmax**: Steady-state serum concentration following `0.5 mg/day` for 1 year averages **`40 ng/mL` (`75.7 nM` at MW `528.54`)** (OpenFDA). Dutasteride is **`99.0%` bound to albumin** and **`96.6%` bound to α1-acid glycoprotein** (`fu ≤ 1.0%`; OpenFDA).
  - **Unbound steady-state concentration** = `75.7 nM × ≤0.01` = **`≤0.76 nM`**.
- **BBB Penetration**: Highly lipophilic (`ALogP 6.58`, `PSA 58.20 Å²`), crosses the BBB and suppresses central 5α-reductase-mediated neurosteroidogenesis (allopregnanolone blockade; PMID:26272051, PMID:41718149, PMID:42492846), though direct human CSF dutasteride concentrations are unmeasured.

## 2. ChEMBL Properties, Potency, and Safety Warnings
- **ChEMBL (`CHEMBL1200969`)**: Phase `4`, `oral=true`, `black_box_warning=0`, `withdrawn_flag=false`, first approved `2001`, `MW 528.54`, `ALogP 6.58`, `PSA 58.20`, `2` Ro5 violations (`MW > 500`, `ALogP > 5`), `QED 0.43`.
- **Targets vs. NLRP3**: Potent dual **5α-reductase (`SRD5A1/2`)** inhibitor (`SRD5A1 IC50 = 4.0 nM`, `pChEMBL = 8.40`) and **Glycine receptor α1** modulator (`EC50 = 330 nM`, `pChEMBL = 6.48`). Zero experimental `NLRP3` bioactivity in ChEMBL (`132` records) or EuropePMC; docking `-10.712 kcal/mol` (`md_verdict: null`).
- **Safety**: **Contraindicated in pregnancy** (male fetal external genitalia teratogenicity; `3.4 ng/mL` semen partitioning; OpenFDA); causes sexual dysfunction (`4.1–15.8%`, PMID:27672412, PMID:43074572), persistent semen reductions (PMID:40114308), PSA masking/high-grade prostate cancer detection bias (PMID:36343082), and elevated **depression risk** (`HR 1.68`, 95% CI `1.43–1.96` in 2.24M Swedish men, PMID:36547981; FAERS psychiatric signals in PMID:42041803).

## 3. ClinicalTrials.gov & Audit Rationale
- **Trials**: `143` total trials (`14` in aging queries, including `NCT00309855` GH in aging men and `NCT00303446` SBMA); none target NLRP3 inflammasome.
- **Conclusion**: Sub-nanomolar unbound exposure (`≤0.76 nM`) cannot engage an unvalidated NLRP3 hit while maximally inhibiting `SRD5A1/2` (`>90–95%` DHT suppression) with neurosteroid/teratogenic liabilities.