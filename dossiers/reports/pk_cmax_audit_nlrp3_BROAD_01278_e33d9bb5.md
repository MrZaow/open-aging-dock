<!-- task_key=pk_cmax_audit:nlrp3_BROAD_01278 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

### Dose & Oral Bioavailability (%F)
CW-008 (`CHEMBL4303707`, `InChIKey: KCIMKTNQCUDTFI-UHFFFAOYSA-N`, PubChem CID `59528098`, CAS `1134613-19-6`, MW `420.38 g/mol`, `max_phase = None`, `oral = False`) is an early preclinical pyrazole-pyridine activator of the cAMP/PKA/CREB osteogenic pathway (`PMID:22886506`) also used as an in vitro PKA positive control (`PMID:33784946`). Searches across ChEMBL, PubChem, ClinicalTrials.gov, openFDA, and EuropePMC confirm **zero human dosing, zero clinical trials, zero FDA labels, and zero human or animal `%F` data**.

### Plasma Cmax & Unbound Fraction vs Target Exposure
No quantitative `Cmax`, `AUC`, `t1/2`, or `%` PPB data exist in ChEMBL, PubChem, or EuropePMC (`ALogP = 3.81`, `PSA = 97.20 A^2`, `HBD = 2`, `HBA = 6`, `Ro5 = 0`). ChEMBL (`CHEMBL4303707`) and PubChem (`5` assays) contain only screening negative/weak controls: inactive against human `HDAC6` (`1.3-8.5%` inhibition) and SARS-CoV-2 (`-0.08 to 8.3%` at `10 uM`; `27.8%` 3CL-Pro at `20 uM`). **Zero NLRP3 biochemical IC50 is verified** (`-9.76 kcal/mol` docking, `STABLE_BINDER 2.311 A`).

### BBB Penetration & Tissue Distribution
With `PSA = 97.20 A^2` (exceeding typical `~90 A^2` passive CNS entry limits) and `2` H-bond donors (`MW = 420.38 Da`), passive BBB penetration is expected to be poor; no CSF or brain PK measurements have been reported (`PMID:22886506` focused on MSC/osteoblast bone formation).

### ClinicalTrials.gov Aging/Safety Cross-Check
ClinicalTrials.gov lists **0 trials** (**0 aging trials**). No hERG or cytotoxicity alerts are recorded in ChEMBL, though chronic systemic cAMP/PKA activation carries theoretical cardiovascular/metabolic and bone/tumor-microenvironment pleiotropy (`PMID:38233872`).

### Final PK Verdict
**`PK_LOW_EXPOSURE`**: Preclinical PKA tool CW-008 (`CHEMBL4303707`) has **zero human or quantitative animal PK (`%F`/`Cmax`/`PPB` unmeasured)**, unfavorable `PSA = 97.20 A^2` for CNS access, and zero verified NLRP3 potency.