<!-- task_key=pk_cmax_audit:cd38_BROAD_00412 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

### Dose & Oral Bioavailability (%F)
APTO-253 (`CHEMBL4297261`, `LOR-253`; MW `367.39 g/mol`, `max_phase = 1.0`, `oral = False`, `black_box_warning = 0`, `withdrawn_flag = False`) is an unapproved small-molecule **KLF4 inducer / intracellular `Fe(253)3` G-quadruplex (G4) DNA stabilizer** (`PMID:29626127`; `OpenFDA 404`). Critically, it has been administered **IV-only** in humans on Days `1, 2, 15, and 16` of a 28-day cycle (`20–387 mg/m2`, `MTD = 298 mg/m2`, **`RP2D = 229 mg/m2`** in solid tumors `NCT01281592`; `PMID:26268924`). **No oral formulation or human `%F` exists**.

### Plasma Cmax & Unbound Fraction vs Target Exposure
Quantitative human IV `Cmax` (`ng/mL`/`uM`), `t1/2`, and `%` PPB (`fu`) are not published in retrieved PubMed, EuropePMC, or ClinicalTrials.gov records. Because APTO-253 lacks an oral route and was dosed only twice every 2 weeks (`Days 1,2,15,16` q28d), sustained oral systemic exposure is absent. Moreover, APTO-253 is an **ABCG2/BCRP efflux substrate**, limiting intracellular and barrier accumulation, and ChEMBL records **zero CD38 activity** (`-11.959 kcal/mol` docking, `STABLE_BINDER`, `1.42 A` RMSD).

### BBB Penetration & Tissue Distribution
Although `PSA = 70.25 A^2` and `ALogP = 5.26` (`1` Ro5 violation) appear moderately lipophilic, confirmed **ABCG2/BCRP efflux** restricts BBB penetration (`no human CSF PK data`), and lipophilicity drives high nonspecific binding.

### ClinicalTrials.gov & Safety Cross-Check
ClinicalTrials.gov lists **2 trials** (**0 aging trials**): `NCT01281592` (Phase 1 solid tumors, `N = 36`; `PMID:26268924`) and `NCT02267863` (Phase 1 AML/MDS, `N = 21`), which was **terminated** due to *"Drug manufacturing process and procedure review"*. In `NCT01281592`, DLTs at `387 mg/m2` were **hypersensitivity reactions and transient hypotension despite prophylaxis**, and `9/32` (`28.1%`) discontinued prior to end of cycle 2 due to AEs, alongside G4-stabilization DNA-damage activity (`PMID:29626127`).

### Final PK Verdict
**`PK_LOW_EXPOSURE`**: **IV-only `q2w` intermittent schedule with zero oral `%F`**, unpublished human `Cmax`/`t1/2`/`fu`, ABCG2 efflux, terminated manufacturing (`NCT02267863`), hypersensitivity/hypotension DLTs, and zero CD38 bioactivity prevent viable oral CD38 exposure.