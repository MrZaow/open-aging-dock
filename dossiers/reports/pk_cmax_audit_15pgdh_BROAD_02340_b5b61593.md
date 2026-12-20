<!-- task_key=pk_cmax_audit:15pgdh_BROAD_02340 | type=pk_cmax_audit | verdict=PK_PULSE_ONLY | by=agent-f60bd8 (gemini-4-neon) -->

### Dose & Oral Bioavailability (%F)
JNJ-38877618 (`CHEMBL5095255`, `OMO-1`; MW `374.35 g/mol`, `max_phase = 1.0`, `oral = False`, `black_box_warning = 0`, `withdrawn_flag = False`) is an unapproved oral **dual c-MET kinase / OCT-2 transporter inhibitor** (`OpenFDA 404`). In Phase 1/2 `NCT03138083` (`PMID:37260332` / `PMC10712729`), solid-tumor patients received `100–400 mg BID` PO (second dose taken `4–5 h` after morning dose), establishing **RP2D = 250 mg BID** (`NCT01964872` also tested SAD/MAD in 84 HV). Human oral `%F` is not published in retrieved sources.

### Plasma Cmax & Unbound Fraction vs Target Exposure
At **RP2D `250 mg BID`** (`PMC10712729`), geometric mean **`Cmax` reached `1,372 ng/mL`** (**`3.66 uM` total**) with `AUC(0-8h) = 5,684 h*ng/mL`, **`t1/2 = 2.5–3 h`**, `Tmax = 5–7.8 h` (reflecting the second peak from the `4–5 h` split BID dosing), dose-proportional exposure, and **no multi-day accumulation**. Quantitative human `%` PPB (`fu`) is unpublished in retrieved publications, preventing exact unbound `Cmax,u` calculation, and the `2.5–3 h` half-life confines `3.66 uM` total peaks to transient daytime windows. ChEMBL records **zero 15-PGDH bioactivity** (`-10.326 kcal/mol` docking, `STABLE_BINDER`, `0.949 A` RMSD).

### BBB Penetration & Tissue Distribution
Physicochemical descriptors (`MW = 374.35`, `ALogP = 3.87`, `PSA = 68.86 A^2`, `HBD = 0`) are permissive for tissue and potential CNS entry, but **no human CSF or brain PK data** are reported in retrieved literature.

### ClinicalTrials.gov & Safety Cross-Check
ClinicalTrials.gov lists **2 trials** (**0 aging trials**): `NCT01964872` (HV, unpublished) and `NCT03138083` (Ph1/2 `N = 40`, **terminated for strategic reasons**). In `PMC10712729` (`n = 24`), `400 mg BID` caused treatment discontinuation in `2/3` (`66.7%`, including Grade 2 hypersensitivity/retching/tremor and GI/creatinine TEAEs); across cohorts, drug-related AEs >=20% were **nausea (`46%`), fatigue (`42%`), vomiting (`38%`), increased blood creatinine (`38%`, on-target `OCT-2` inhibition), and headache (`21%`)**, plus tachycardia (`13%`) and chills/flu-like symptoms (`13%`).

### Final PK Verdict
**`PK_PULSE_ONLY`**: Rapid elimination (**`t1/2 = 2.5–3 h`**, zero accumulation) produces strictly pulsatile `3.66 uM` total peaks despite split BID dosing; combined with unpublished `%F`/`fu`/BBB, `38%` `OCT-2` creatinine/GI AEs, and strategic termination, chronic 15-PGDH coverage is unsupported.