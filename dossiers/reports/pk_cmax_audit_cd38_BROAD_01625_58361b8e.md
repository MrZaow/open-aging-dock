<!-- task_key=pk_cmax_audit:cd38_BROAD_01625 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

### Dose & Oral Bioavailability (%F)
Entasobulin (`CHEMBL428957` via PubChem CID `10203597`, `InChIKey: LJIUXAHLYIPHOK-UHFFFAOYSA-N`, CAS `501921-61-5`, MW `439.90 g/mol`, `max_phase = None`, `oral = False`) is a preclinical 6-quinolinyl indolyl-3-glyoxylamide anticancer derivative related to indibulin (`D-24851`). It has **zero clinical trials, zero FDA labels, and zero published human or animal `%F` / PK parameters**. Even its closest clinical analog indibulin (`D-24851`) exhibited poor/dissolution-limited nonlinear oral absorption and high interpatient PK variability in Phase 1 solid-tumor trials (`PMID:19404582`, `PMID:17146730`).

### Plasma Cmax & Unbound Fraction vs Target Exposure
No `Cmax`, `AUC`, `t1/2`, or `%` PPB values exist for entasobulin. With `MW = 439.90 g/mol`, **`ALogP = 5.71`**, `PSA = 63.99 A^2`, and `Ro5 = 1`, entasobulin is poorly water-soluble and heavily protein-bound. Crucially, ChEMBL (`CHEMBL428957`) and PubChem (`AID 324961`) report **potent cytotoxic activity: `IC50 = 50.0 nM` against human `HL60/TX1000` leukemia cells (72 h MTT assay)**. Patent literature for the exact 6-quinolinyl indolylglyoxylamide class (`WO2004/2005`) identifies these compounds as **dual inhibitors of tubulin polymerization and topoisomerase II** that induce mitotic arrest and apoptosis, whereas **zero CD38 enzymatic IC50** exists (`-10.967 kcal/mol` docking, `STABLE_BINDER 1.649 A`).

### BBB Penetration & Tissue Distribution
Despite `PSA = 63.99 A^2`, extreme lipophilicity (`ALogP = 5.71`) and absence of any systemic PK data preclude prediction of free CNS or peripheral CD38 exposure; moreover, microtubule destabilizers carry mitotic/neurotoxicity risks (`PMID:36541944`).

### ClinicalTrials.gov Aging/Safety Cross-Check
ClinicalTrials.gov lists **0 trials** (**0 aging trials**). As a **50 nM cytotoxic** microtubule-disrupting / topoisomerase II-targeting antineoplastic scaffold (`CHEMBL428957`, `AID 324961`), systemic exposure sufficient for micromolar CD38 modulation would cause severe mitotic cytotoxicity, bone marrow suppression, and off-target apoptosis.

### Final PK Verdict
**`PK_SAFETY_BLOCK`**: Entasobulin (`CHEMBL428957`) is a **50 nM cytotoxic** tubulin/topoisomerase II inhibitor (`HL60/TX1000 IC50 = 50 nM`) with `ALogP = 5.71`, zero human/animal PK, and zero verified CD38 potency.