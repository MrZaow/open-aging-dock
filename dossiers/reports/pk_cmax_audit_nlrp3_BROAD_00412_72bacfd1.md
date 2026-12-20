<!-- task_key=pk_cmax_audit:nlrp3_BROAD_00412 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

### Dose & Oral Bioavailability (%F)
APTO-253 (`CHEMBL4297261`, `LOR-253`; MW `367.39 g/mol`, `max_phase = 1.0`, `oral = False`, `black_box_warning = 0`, `withdrawn_flag = False`) is an unapproved small-molecule **KLF4 inducer / intracellular `Fe(253)3` G-quadruplex (G4) DNA stabilizer** (`PMID:29626127`; `OpenFDA 404`). Clinical dosing is **IV-only** on Days `1, 2, 15, and 16` every 28 days (`20–387 mg/m2`, `MTD = 298 mg/m2`, **`RP2D = 229 mg/m2`** in `NCT01281592`; `PMID:26268924`). **No oral formulation or human `%F` data exist**.

### Plasma Cmax & Unbound Fraction vs Target Exposure
Quantitative human IV `Cmax` (`ng/mL`/`uM`), `t1/2`, and `%` PPB (`fu`) are not published in retrieved PubMed, EuropePMC, or ClinicalTrials.gov records. An **IV-only biweekly schedule** cannot maintain chronic oral systemic exposure, and **ABCG2/BCRP efflux** limits cellular/tissue accumulation. ChEMBL records **zero NLRP3 inflammasome bioactivity** (`-10.203 kcal/mol` docking, `STABLE_BINDER`, `0.996 A` RMSD).

### BBB Penetration & Tissue Distribution
Despite moderate `PSA = 70.25 A^2` and `ALogP = 5.26` (`1` Ro5 violation), confirmed **ABCG2/BCRP transporter efflux** impairs blood-brain barrier entry (`no human CSF PK reported`), while high lipophilicity increases nonspecific plasma/tissue binding.

### ClinicalTrials.gov & Safety Cross-Check
ClinicalTrials.gov lists **2 trials** (**0 aging trials**): `NCT01281592` (`N = 36` solid tumors; `PMID:26268924`) and `NCT02267863` (`N = 21` AML/MDS), **terminated** for *"Drug manufacturing process and procedure review"*. In `NCT01281592`, `387 mg/m2` caused **DLT hypersensitivity reactions and transient hypotension despite prophylaxis**, and `9/32` (`28.1%`) discontinued before completing Cycle 2 due to AEs, alongside G4-mediated DNA damage induction (`PMID:29626127`).

### Final PK Verdict
**`PK_LOW_EXPOSURE`**: **IV-only `q2w` administration with zero oral `%F`**, unpublished human `Cmax`/`t1/2`/`fu`, ABCG2 efflux, terminated AML trial (`NCT02267863`), hypersensitivity/hypotension DLTs, and zero NLRP3 bioactivity prevent achievable oral NLRP3 exposure.