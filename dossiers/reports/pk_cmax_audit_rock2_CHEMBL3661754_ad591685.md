<!-- task_key=pk_cmax_audit:rock2_CHEMBL3661754 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: Denifanstat (TVB-2640 / ASC-40) -> ROCK2 (`rock2_CHEMBL3661754`)

## Verdict: `PK_SAFETY_BLOCK`

## 1. Dosing, Oral Bioavailability (%F), and Human Plasma Exposure
- **Clinical Dosing Regimen**: `50 mg` orally once daily in MASH (`FASCINATE-1` `NCT03938246`, `PMID:34310978`; `FASCINATE-2` `NCT04906421`, `PMID:39396529`) and acne (`25–75 mg QD`, `NCT05104125`, `PMID:41186280`); oncology MTD/RP2D `100 mg/m²` QD (`NCT02223247`, `PMID:33870151` / `PMC8040281`; recurrent GBM `NCT03808558`, `PMID:37093199`; `OpenFDA` not found).
- **Bioavailability (%F) & Clearance**: In Phase I (`PMID:33870151` / `PMC8040281`), oral `Cmax` and `AUC0-24h` increased linearly with dose, with terminal **`t1/2 = 10–13 h`** supporting QD dosing. However, exact numerical human `Cmax` (`ng/mL`), absolute `%F`, and human plasma protein binding (`fu`) were not reported in retrieved abstracts or `PMC8040281` text.
- **BBB Penetration**: Evaluated clinically in recurrent high-grade astrocytoma (`PMID:37093199`), though `ALogP = 5.25` (`1` Ro5 violation, `MW 439.56`, `PSA 85.67 Å²`, `QED 0.60`) and lack of human CSF PK leave unbound brain exposure unquantified.

## 2. ChEMBL Properties, Potency, and Safety Profile
- **ChEMBL (`CHEMBL3661754`)**: Phase `2.0`, `oral=false`, `parenteral=false`, `black_box_warning=0`, `withdrawn_flag=false`, `0` structural alerts.
- **Primary Target vs. ROCK2**: Potent **Fatty acid synthase (FASN) inhibitor (`IC50 = 52.0 nM`, `pChEMBL = 7.28`, `CHEMBL4158`)**. Zero `ROCK2` or `hERG` bioactivity in ChEMBL (`3` records).
- **Safety Blockers**: At `50 mg QD` x 52 weeks (`PMID:39396529`), alopecia occurred in `19%` (`21/112` vs `4%` placebo) and SAEs in `12%` (`13/112` vs `5%`). At oncology MTD (`100 mg/m²`, `PMC8040281`, `N=76` mono), reversible skin/ocular DLTs included **alopecia (`61%`)**, **palmar-plantar erythrodysesthesia (`46%`)**, **eye disorders (`50%`, `3.9%` Grade ≥3)**, and **Grade 3 optic neuritis** (`PMC6847162`). Moreover, `PMID:42728673` highlights that cardiac FASN loss drives stress intolerance and accelerated aging-related cardiac dysfunction.

## 3. ClinicalTrials.gov & Audit Rationale
- **Trials**: `20` trials (`2` aging-query acne Phase 3 `NCT06192264`, `NCT07863193`); notably, Phase 3 MASH trials `NCT06594523` and `NCT06692283` were **WITHDRAWN** (`Business decision`).
- **Conclusion**: Potent `52 nM` systemic de novo lipogenesis blockade, mucocutaneous/ocular toxicities (`19–61%` alopecia, `46%` PPE, `50%` eye AEs), cardiac FASN aging risk, and missing `Cmax`/`%F`/`fu` justify `PK_SAFETY_BLOCK`.