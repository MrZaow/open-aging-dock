<!-- task_key=pk_cmax_audit:rock2_CHEMBL4167360 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: IDH305 -> ROCK2 (`rock2_CHEMBL4167360`)

## Verdict: `PK_SAFETY_BLOCK`

## 1. Dosing, Oral Bioavailability (%F), and Human Plasma Exposure
- **Clinical Dosing Regimen**: `75–750 mg` orally twice daily in Phase 1 AML/MDS (`NCT02381886`, `N=41` reported in `PMID:35353219`); `550 mg BID` planned in withdrawn Phase 2 glioma (`NCT02977689`; `OpenFDA` not found).
- **Bioavailability (%F) & Clearance**: Rapid oral absorption with mean **`t1/2 = 4–10 h`** across doses, moderate interpatient variability, and less-than-dose-proportional exposure increases (`PMID:35353219`). Complex **CYP3A4 substrate, time-dependent inhibitor, and inducer** showing net `1.5–1.9×` repeat-dose accumulation in humans and PBPK models (`PMID:42537564`). Quantitative human `Cmax` (`ng/mL`), absolute `%F`, and `PPB%` (`fu`) were not reported in retrieved abstracts (`PMC11798246` XML timed out).
- **BBB Penetration**: Designed as a brain-penetrant allosteric IDH1 inhibitor with demonstrated rodent brain exposure (`PMID:29057061`, `PMID:35353219`; `MW 490.46`, `ALogP 5.12`, `PSA 93.13 Å²`, `1` Ro5 violation, `QED 0.48`), though human CSF PK is unpublished.

## 2. ChEMBL Properties, Potency, and Safety Profile
- **ChEMBL (`CHEMBL4167360`)**: Phase `2.0`, `oral=false`, `parenteral=false`, `black_box_warning=0`, `withdrawn_flag=false`, `0` structural alerts.
- **Primary Target vs. ROCK2**: Selective **mutant IDH1 (`CHEMBL2007625`) inhibitor (`IC50 = 73.0 nM`, `pChEMBL = 7.14`)**. Zero `ROCK2` or `hERG` bioactivity in ChEMBL (`3` records).
- **Safety Blockers**: Phase 1 (`NCT02381886`, `PMID:35353219`) was **prematurely halted due to a narrow therapeutic window** without declaring an RP2D: `53.7%` had study-drug-related AEs, led by **hepatotoxicity** (increased blood bilirubin `14.6%`, `ALT` increased `12.2%`, `AST` increased `12.2%`), **Grade 3/4 differentiation syndrome (`7.3%`)**, and **Grade 3/4 tumor lysis syndrome (`7.3%`)**. Moreover, Novartis **withdrew `NCT02977689`** explicitly *"due to safety evaluation of IDH305 compound."*

## 3. ClinicalTrials.gov & Audit Rationale
- **Trials**: `5` trials (`NCT02381886` active-not-recruiting; `NCT02826642`, `NCT02977689`, `NCT02987010` withdrawn), `0` aging trials.
- **Conclusion**: Clinical termination for narrow therapeutic window, hepatotoxicity, and Grade 3/4 differentiation/tumor lysis syndromes enforces `PK_SAFETY_BLOCK`.