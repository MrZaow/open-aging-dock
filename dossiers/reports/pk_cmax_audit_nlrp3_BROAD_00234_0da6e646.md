<!-- task_key=pk_cmax_audit:nlrp3_BROAD_00234 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: AGN-195183 (NRX195183) -> NLRP3 (`nlrp3_BROAD_00234`)

## Verdict: `PK_LOW_EXPOSURE`

## 1. Dosing, Oral Bioavailability (%F), and Human Plasma Exposure
- **Clinical Regimen & Status**: Selective RAR-alpha (`RARa`) agonist (`NRX195183`, `IRX-5183`, `VTP-195183`; `CHEMBL107430`, `max_phase=2.0`, OpenFDA `404`). Evaluated orally in 2 Phase 2 acute promyelocytic leukemia (APL) trials: `NCT00675870` (daily oral soft gelatin capsules for 90 days + two 3-month maintenance cycles; status `UNKNOWN`, `N=65`) and `NCT00670150` (`30 mg/m2 PO daily` for 3 months + arsenic trioxide; `WITHDRAWN`, `N=0`, `whyStopped: "sponsor withdrew support"`).
- **Human PK & BBB Parameters**: **Zero human plasma `Cmax`, oral `%F`, `t1/2`, human plasma protein binding (`fu`), or CSF/BBB concentrations** are published in EuropePMC, PubMed, ChEMBL, or ClinicalTrials.gov. Preclinical studies used daily oral dosing in rats (67 days in chronic glomerulonephritis, `PMID:14712350`) and mice (heterotopic ossification, `PMID:19725108`; AML1-ETO leukemia, `PMID:23228968`). High lipophilicity (`ALogP 5.62`, `1` Ro5 violation; `MW 437.87`, `PSA 86.63 A^2`, `HBD 3`, `QED 0.58`) limits aqueous solubility.

## 2. ChEMBL Properties, Potency, and Off-Target Liabilities
- **ChEMBL (`CHEMBL107430`)**: `max_phase=2.0`, `oral=false` (metadata gap), `black_box_warning=0`, `withdrawn_flag=false`, `0` drug warnings, `1` Ro5 violation (`ALogP 5.62`), `QED 0.58`.
- **Potency vs. NLRP3**: Ultra-potent **Retinoic Acid Receptor alpha (`RARa`, `CHEMBL2055`) agonist** (`Kd = 3.0 nM`, `pChEMBL = 8.52`; transcriptional `EC50 = 200.0 nM`, `80%` efficacy vs ATRA) with `>300,000-fold` binding selectivity over `RARb` and `RARg` (`Kd > 1,000,000 nM`; `PMID:12372520`). Strongly inhibits breast cancer cell proliferation (`T47D IC50 = 1.4 nM`, `SK-BR-3 IC50 = 11.0 nM`; `PMID:12372520`) and drives myeloid differentiation (`PMID:27412076`), while showing minimal CYP inhibition (`CYP3A4/2D6/2C19 IC50 = 25,000 nM`; `PMID:29288071`). Zero experimental `NLRP3` bioactivity in ChEMBL (`4` potent records); docking `-9.719 kcal/mol` (`STABLE_BINDER`, `3.0 A`).
- **Safety Considerations**: Although topical irritation was `0.0` in mice (`PMID:12372520`), systemic retinoid `RARa` activation (`3.0 nM` `Kd`) carries class liabilities (teratogenicity, mucocutaneous/metabolic effects, and APL differentiation risks; `PMID:37509198`).

## 3. ClinicalTrials.gov & Audit Rationale
- **Trials**: `2` APL Phase 2 trials (`NCT00675870` `UNKNOWN`, `NCT00670150` `WITHDRAWN`); zero aging or `NLRP3` trials.
- **Conclusion**: Complete absence of published human `Cmax`, `%F`, or `fu` data, discontinued/withdrawn Phase 2 development, `ALogP 5.62`, and `1.4–3.0 nM` `RARa`/antiproliferative potency establish `PK_LOW_EXPOSURE` for `NLRP3`.