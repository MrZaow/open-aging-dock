<!-- task_key=pk_cmax_audit:cd38_BROAD_01511 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: Dovitinib -> CD38 (`cd38_BROAD_01511`)

## Verdict: `PK_SAFETY_BLOCK`

## 1. Dosing, Oral Bioavailability (%F), and Human Plasma Exposure
- **Clinical Dosing Regimen**: Discontinued/unapproved Phase 3 oral multikinase TKI (`OpenFDA 404`; ChEMBL `max_phase=3.0`) dosed at **`500 mg` orally once daily on a `5-days-on / 2-days-off` intermittent schedule** (PMID:25572783, PMID:27681579).
- **Human Plasma Cmax & PK**: At `300 mg` (`5-on/2-off`) in solid-tumor patients (PMID:29101463), steady-state geometric mean **`Cmax = 144 ng/mL` (`367 nM` at MW `392.44`; `41% CV`)** and `AUC0-72h = 2,880 ng·h/mL` (CYP1A2 inhibitor fluvoxamine raises `Cmax` `+80%` to `259 ng/mL` and `AUC` `+188%`). Binds human serum albumin (PMID:40582029), though exact human `%F`, `fu`, and CSF PK are not quantitatively reported in retrieved abstracts (`PSA 94.04 Å²`, `ALogP 2.54`, typical P-gp/BCRP-limited RTK brain entry, PMID:42589248).

## 2. ChEMBL Properties, Potency, and Safety Warnings
- **ChEMBL (`CHEMBL522892`)**: `max_phase=3.0`, `black_box_warning=0`, `withdrawn_flag=false`, `MW 392.44`, `ALogP 2.54`, `PSA 94.04`, `0` Ro5 violations, `QED 0.49`.
- **Targets vs. CD38**: Pan-RTK inhibitor with **`IC50 = 3.0 nM` (`pChEMBL = 8.52`) against `VEGFR1`, `VEGFR3`, `FGFR3`, `KIT`, `CSF1R`, and `FLT3`**. Zero experimental `CD38` activity in ChEMBL (`560` records); docking `-11.16 kcal/mol` (`STABLE_BINDER`, `RMSD 1.426 Å`).
- **Safety & Development Termination**: Failed Phase 3 mRCC superiority vs sorafenib (PMID:25572783) and terminated (`PMID:28736761`). At `500 mg` (`5-on/2-off`, `n=173`, PMID:27681579), caused **diarrhea (`60%`), nausea (`53%`), fatigue (`45%`), and vomiting (`43%`)**; in `PMID:28736761`, **100% of patients had grade ≥3 TRAEs** (fatigue, elevated GGT, lymphopenia), alongside VEGFR/FGFR-class cardiotoxicity (PMID:42180939) and hand-foot skin reactions.

## 3. ClinicalTrials.gov & Audit Rationale
- **Trials**: `49` oncology trials (`NCT01514526`, `NCT01417143`, `NCT01528345` terminated); `0` aging trials.
- **Conclusion**: Unapproved/terminated pan-VEGFR/FGFR/FLT3 TKI (`3 nM`) with severe GI, hepatic, lymphopenic, and cardiovascular toxicities and zero `CD38` potency triggers `PK_SAFETY_BLOCK`.