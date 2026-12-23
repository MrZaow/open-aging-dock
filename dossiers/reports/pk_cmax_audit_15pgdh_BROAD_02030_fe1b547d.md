<!-- task_key=pk_cmax_audit:15pgdh_BROAD_02030 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

### Dose & Oral Bioavailability (%F)
GSK2606414 (`CHEMBL2171124`, `InChIKey: SIXVRXARNAVBTC-UHFFFAOYSA-N`, MW `451.45 g/mol`, `max_phase = None`, `oral = False`) is a first-in-class preclinical ATP-competitive PERK inhibitor (`PMID:22827572`) with **zero human clinical trials and no FDA label**. ChEMBL records preclinical oral PK across three species:
- **CD-1 mouse** (`18.3 mg/kg PO` / `1.7 mg/kg IV`): **`%F = 62.0%`**, `AUC0-t = 6,017.1 ng*h/mL` (PO), `t1/2 = 2.5 h` (IV).
- **Sprague-Dawley rat** (`4.2 mg/kg PO` / `2.1 mg/kg IV`): **`%F = 100.0%`**, `AUC0-t = 6,575.8 ng*h/mL` (PO), `CL = 21.5 mL/min/kg`, `Vdss = 3.8 L/kg`, `t1/2 = 2.5 h`.
- **Beagle dog** (`4.1 mg/kg PO` / `2.7 mg/kg IV`): **`%F = 72.0%`**, `AUC0-t = 3,848.5 ng*h/mL` (PO), `CL = 12.5 mL/min/kg`, `Vdss = 8.2 L/kg`, `t1/2 = 10.6 h`.

### Plasma Cmax & Unbound Fraction vs Target Exposure
Human `Cmax` and `%` PPB are uncharacterized (`ALogP = 4.37`, `PSA = 77.04 A^2`). Preclinical mouse efficacy/tox studies commonly dosed `50-150 mg/kg PO` (`59%` BxPC-3 xenograft TGI in ChEMBL). ChEMBL potencies reveal extreme off-target potency relative to unverified 15-PGDH (`-10.983 kcal/mol` docking, **0 nM 15-PGDH IC50**): **`PERK (EIF2AK3) IC50 = 0.4 nM`**, **`RIPK1 IC50 = 18.0-18.2 nM`** (`PMID:28452996`), **`c-Kit IC50 = 154 nM`**, **`Aurora B IC50 = 407 nM`**, `BRK = 412 nM`, `HRI = 420 nM`, `c-MER = 474 nM`, `DDR2 = 524 nM`, `PKR = 696 nM`, and **`CYP2C8 IC50 = 890 nM`** (DDI flag). Furthermore, at micromolar levels GSK2606414 paradoxically **activates GCN2** to trigger the integrated stress response (`PMID:37684277`).

### BBB Penetration & Tissue Distribution
GSK2606414 (`PSA = 77.04 A^2`) is **CNS-penetrant** in mice, suppressing brain PERK-eIF2alpha phosphorylation in prion, tauopathy, Parkinson's, and ALS models (`PMID:24107777`, `PMID:26450683`, `PMID:29355603`, `PMID:38359044`).

### ClinicalTrials.gov Aging/Safety Cross-Check
ClinicalTrials.gov lists **0 trials**. **Critical safety block**: Chronic systemic PERK inhibition by GSK2606414 causes **severe pancreatic toxicity** in mice — exocrine/endocrine secretory cell damage, **significant body weight loss, and hyperglycemia/diabetes** (`PMID:25741597` / `PMC4385927`, `PMID:39804912`), prompting replacement by ISRIB (`PMC4385927`) or less toxic partial modulators. In zebrafish, GSK2606414 (`10 uM`) evokes **Wolcott-Rallison syndrome**–like skeletal, neuromuscular, cardiac, and diabetic defects (`PMID:41686355`).

### Final PK Verdict
**`PK_SAFETY_BLOCK`**: Despite high preclinical oral bioavailability (`%F = 62-100%`) and BBB entry, GSK2606414 causes **severe on-target pancreatic toxicity, weight loss, and diabetes** (`PMID:25741597`, `PMID:39804912`) via `0.4 nM` PERK inhibition alongside `18 nM` RIPK1 and `890 nM` CYP2C8 off-target liabilities, with zero human PK or 15-PGDH validation.