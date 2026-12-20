<!-- task_key=pk_cmax_audit:15pgdh_BROAD_00318 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

### Dose & Oral Bioavailability (%F)
AMG 517 (`CHEMBL229430`; MW `430.41 g/mol`, `max_phase = 1.0`, `oral = False`, `black_box_warning = 0`, `withdrawn_flag = False`) is an investigational oral **TRPV1 antagonist** (`IC50 = 0.5–0.8 nM`) with **no FDA label** (`OpenFDA 404`) and **0 ClinicalTrials.gov records**. It was tested orally in Phase 1 SAD/MAD and dental molar-extraction pain trials (`PMID:18337008`), but exact clinical milligram doses and human oral `%F` are not published in retrieved abstracts; `PMID:18543293` documents **poor aqueous solubility** requiring formulation work.

### Plasma Cmax & Unbound Fraction vs Target Exposure
Quantitative human `Cmax` (`ng/mL`/`nM`), `t1/2`, and `%` PPB (`fu`) values are not published in retrieved PubMed, EuropePMC, or ChEMBL sources (`ALogP = 5.52`, `PSA = 77.00 A^2`, `1` Ro5 violation). Critically, human thermoregulatory toxicity scaled directly with plasma drug concentration (`PMID:18337008`), leaving **zero safe window** above sub-nanomolar `0.5–0.8 nM` TRPV1 engagement. Moreover, ChEMBL lists **zero 15-PGDH activity**, and docking itself was poor (`-9.805 kcal/mol`, **`MARGINAL_BINDER`**, `3.12 A` RMSD).

### BBB Penetration & Tissue Distribution
With `MW = 430.41`, `PSA = 77.00 A^2`, and `ALogP = 5.52`, brain penetration and spinal `DLF`/`LPB-raphe` TRPV1-mediated cold-defense thermogenesis occur systemically (`PMID:37187834`), though human CSF PK concentrations were never published.

### ClinicalTrials.gov & Safety Cross-Check
ClinicalTrials.gov returns **0 trials** (**0 aging trials**). In Phase 1 SAD/MAD and post-molar extraction studies (`PMID:18337008`), systemic TRPV1 blockade elicited **marked, plasma-concentration-dependent, long-lasting hyperthermia exceeding `40 deg C`**, forcing clinical discontinuation and leading the authors to conclude that *"TRPV1-selective antagonists like AMG 517 cannot be developed for systemic use"* (`PMID:18337008`, `PMID:28806222`).

### Final PK Verdict
**`PK_SAFETY_BLOCK`**: Concentration-dependent **human hyperthermia `>40 deg C`**, explicit clinical termination against systemic use (`PMID:18337008`), poor solubility, unpublished human `Cmax`/`%F`/`fu`, and `MARGINAL_BINDER` (`3.12 A`) 15-PGDH status constitute an absolute safety block.