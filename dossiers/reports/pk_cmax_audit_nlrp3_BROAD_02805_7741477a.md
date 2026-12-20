<!-- task_key=pk_cmax_audit:nlrp3_BROAD_02805 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: MK-0773 -> NLRP3 (`nlrp3_BROAD_02805`)

## Verdict: `PK_SAFETY_BLOCK`

## 1. Dosing, Oral Bioavailability (%F), and Human Plasma Exposure
- **Clinical Dosing Regimen**: Evaluated orally in 3 completed Merck trials: **`50 mg` BID** for 6 months in sarcopenic women `>=65 y` (`NCT00529659`, `PMID:23732550`), `25` or `100 mg` BID for 12 weeks in postmenopausal women (`NCT01011725`), and `75 mg` (`3 x 25 mg`) BID for 12 weeks in older men (`NCT01017458`). No US FDA label (OpenFDA `404`).
- **PK Parameters (%F, Cmax, fu) & BBB**: Quantitative human `%F`, plasma `Cmax`, `t1/2`, human `fu`, and BBB/CSF values are **not published** in EuropePMC, PubMed, ChEMBL, or CT.gov. In vitro HLM profiling revealed extensive CYP-mediated oxidative metabolism generating `>=10` monooxygenated and N-oxygenated metabolites (`PMID:27419898`). Lipophilicity (`ALogP 4.13`, `PSA 90.98 A^2`, `MW 479.60`, `HBD 2`) suggests moderate passive permeability without verified CNS data.

## 2. ChEMBL Properties, Potency, and Safety Warnings
- **ChEMBL (`CHEMBL3221237`)**: `max_phase=2.0`, `black_box_warning=0`, `withdrawn_flag=false`, `0` drug warnings, `0` Ro5 violations, `QED 0.69`.
- **Targets vs. NLRP3**: Potent steroidal 4-aza-steroid **Androgen Receptor modulator (`SARM`, `CHEMBL1871`)** (`EC50 = 0.65 nM`, `IC50 = 6.6 nM`, ChEMBL; `PMID:20356837`) and moderate **5alpha-reductase (`SRD5A2`) inhibitor** (`IC50 = 1.70 ± 0.54 uM`, `PMID:41722875`). Zero `NLRP3` bioactivity (`4` potent ChEMBL records); docking `-10.383 kcal/mol` (`MARGINAL_BINDER`, `3.562 A` RMSD).
- **Clinical Hepatotoxicity & Safety Signals (`NCT00529659` CT.gov Results & `PMID:23732550`)**:
  - **Transaminitis / DILI Signal**: In `170` elderly sarcopenic women (`50 mg BID` x6 mo), **`Alanine aminotransferase (ALT) increased` occurred in `8/81 (9.9%)` vs `1/89 (1.1%)` placebo**, **`AST increased` in `7/81 (8.6%)` vs `1/89 (1.1%)`**, and **`Transaminases increased` in `2/81 (2.5%)` vs `1/89 (1.1%)`**, resolving after drug discontinuation (`PMID:23732550`).
  - **Hematologic & Cardiac AEs**: **`Haematocrit increased` in `8/81 (9.9%)` vs `2/89 (2.2%)`** and `Haemoglobin increased` in `3/81 (3.7%)` vs `1/89 (1.1%)`; SAEs occurred in `12/81 (14.8%)` vs `9/89 (10.1%)` (including `1` congestive heart failure and `1` supraventricular tachycardia on MK-0773).
  - **Clinical Futility**: Increased lean body mass (`+1.26` vs `+0.29 kg`, `p<0.001`) failed to improve muscle strength (`p=0.269`) or physical performance (`PMID:23732550`).

## 3. ClinicalTrials.gov & Audit Rationale
- **Trials**: `3` completed trials (`NCT00529659`, `NCT01011725`, `NCT01017458`), all sarcopenia/osteoporosis/older-adult SARM trials; zero `NLRP3` trials.
- **Conclusion**: `~9–10%` clinical transaminitis/ALT elevation in elderly women, erythrocytosis (`9.9%`), potent `0.65 nM` AR/SARM and `1.7 uM` SRD5A2 liabilities, unquantified human `Cmax`/`%F`, and `MARGINAL_BINDER` status enforce `PK_SAFETY_BLOCK`.