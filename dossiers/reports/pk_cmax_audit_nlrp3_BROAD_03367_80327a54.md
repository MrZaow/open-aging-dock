<!-- task_key=pk_cmax_audit:nlrp3_BROAD_03367 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

### Dose & Oral Bioavailability (%F)
PF-3845 (`CHEMBL1651524`, `InChIKey: NBOJHRYUGLRASX-UHFFFAOYSA-N`, PubChem CID `25154867`, MW `456.47 g/mol`, `max_phase = None`, `oral = False`) is a preclinical piperidine-urea covalent irreversible FAAH1 inhibitor (`PMID:19389627` / `PMC2692831`) that preceded clinical analog `PF-04457845`. It has **zero human clinical trials, zero FDA labels, and zero human `%F` or PK data**. Preclinical rodent studies demonstrate oral and IP pharmacodynamic activity at **`3 mg/kg PO` (`MED` antihyperalgesic in CFA rat; ChEMBL)** and **`10 mg/kg IP` in mice/rats** (`PMID:19389627`, `PMID:39582223`, `PMID:37511157`), though absolute `%F` is not recorded in ChEMBL/retrieved abstracts.

### Plasma Cmax & Unbound Fraction vs Target Exposure
No human or quantitative plasma `Cmax` or `%` PPB values exist (`ALogP = 5.77`, `PSA = 67.35 A^2`, `Ro5 = 1`, predicting high PPB and low free fraction). In ChEMBL (`CHEMBL1651524`), PF-3845 potently and selectively inhibits **`hFAAH1` (`IC50 = 2.0-2.6 nM`, `kinact/Ki = 12,600 /M/s`)** and **`rFAAH1` (`IC50 = 11.5 nM`, `kinact/Ki = 3,900 /M/s`)** while sparing `FAAH2` (`IC50 > 10 uM`) and other serine hydrolases by ABPP (`PMID:19389627`). PubChem BioAssays note weaker micromolar off-target effects (`hMSC proliferation 263.5 nM`; `NF-kB/cytotoxicity counterscreens 10.5-14.9 uM`). Notably, `PMID:36104448` (`PMC9883386`) showed FAAH anchors/stabilizes **NLRP3** and select FAAH inhibitors (`URB597`, `PF-04457845`) induce autophagic NLRP3 degradation, but **direct NLRP3 binding/IC50 for `PF-3845` itself is unverified** (`-10.117 kcal/mol` docking, `STABLE_BINDER 2.388 A`).

### BBB Penetration & Tissue Distribution
With `PSA = 67.35 A^2` and `ALogP = 5.77`, PF-3845 readily crosses the rodent BBB: `10 mg/kg IP` achieves complete brain FAAH inactivation and sustains elevated brain anandamide for `>=24 h` (`PMID:19389627` / `PMC2692831`).

### ClinicalTrials.gov Aging/Safety Cross-Check
ClinicalTrials.gov lists **0 trials** (**0 aging trials**). Unlike BIA 10-2474, PF-3845 showed clean serine-hydrolase ABPP selectivity (`PMID:19389627`) and no behavioral hypothermia/sedation (`PMID:29695817`), though human clinical PK and GLP toxicology remain absent.

### Final PK Verdict
**`PK_LOW_EXPOSURE`**: Preclinical covalent FAAH1 probe PF-3845 (`hFAAH IC50 = 2.0 nM`) has **zero human clinical PK (`Cmax`/`%F`/`PPB` unmeasured)**, `ALogP = 5.77` (`Ro5 = 1`), and unverified direct NLRP3 binding, despite rodent CNS activity at `3-10 mg/kg`.