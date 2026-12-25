<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL108697 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Cmax Safety Audit: `15pgdh_CHEMBL108697` (`CHEMBL108697`)

**Target:** `15pgdh` | **Verdict:** `PK_SAFETY_BLOCK` | **Class:** 7-(3-Fluorobenzyloxy)-3,4-dimethylcoumarin MAO-B inhibitor

### Executive Rationale
Sub-nanomolar human MAO-B inhibition (IC50 = 0.912 nM, pChEMBL 9.04 in PMID:17034132; IC50 = 5.03 nM in PMID:27692996; rat MAO-B IC50 = 2.818-3.0 nM in PMID:11123983, PMID:27692996), human AChE IC50 = 3000.0 nM (PMID:29335210), and RDKit Brenk alert `cumarine`.
No human clinical trials, FDA drug labels/adverse events, or human PK parameters (`Cmax`, `fu`, `%F`, `t1/2`, `Vd`, `CL`) exist for `CHEMBL108697`.

### Human PK & Regulatory Coverage (Live HTTP Queries)
- **ChEMBL (`CHEMBL108697`):** `pref_name=None`, `max_phase=None`, `oral=False`, `first_approval=None`, mechanisms=0, indications=0
- **PubChem PUG-REST (InChIKey `XGJZBERLEOSMIT-UHFFFAOYSA-N`):** CID(s) `807313`
- **ClinicalTrials.gov v2:** 0 studies matching `CHEMBL108697` (0 human trials)
- **EuropePMC:** 0 direct hits for `"CHEMBL108697"` (0 human PK / Cmax studies)
- **OpenFDA (`label` / `event`):** 0 labels / 0 FAERS events
- **Human PK Parameters (`Cmax`, `fu`, `%F`):** 0 human values available (preclinical compound).

### RDKit Physicochemical & Structural Alert Profile
- **Canonical SMILES:** `Cc1c(C)c2ccc(OCc3cccc(F)c3)cc2oc1=O`
- **MW:** 298.31 Da | **ALogP:** 4.13 | **TPSA:** 39.44 A^2
- **HBD / HBA:** 0 / 3 | **RotB:** 3 | **Rings (Arom):** 3 (3) | **Fsp3:** 0.167
- **Lipinski Ro5 violations:** 0 | **QED:** 0.6825
- **PAINS alerts:** None | **Brenk alerts:** cumarine | **MPTP-like scaffold:** No

### Verified ChEMBL Bioactivities (18 records)
- `CHEMBL3358` Amine oxidase [flavin-containing] A (Rattus norvegicus): `IC50 = 575.44 nM` | pChEMBL=6.24 | `CHEMBL1133545` (PMID:11123983)
- `CHEMBL2993` Amine oxidase [flavin-containing] B (Rattus norvegicus): `IC50 = 2.818 nM` | pChEMBL=8.55 | `CHEMBL1133545` (PMID:11123983)
- `CHEMBL4078` Acetylcholinesterase (Electrophorus electricus): `pKinc = 5.11` | pChEMBL=- | `CHEMBL1134601` (PMID:11543689)
- `CHEMBL3358` Amine oxidase [flavin-containing] A (Rattus norvegicus): `IC50 = 575.44 nM` | pChEMBL=6.24 | `CHEMBL1134601` (PMID:11543689)
- `CHEMBL2993` Amine oxidase [flavin-containing] B (Rattus norvegicus): `IC50 = 2.818 nM` | pChEMBL=8.55 | `CHEMBL1134601` (PMID:11543689)
- `CHEMBL2039` Amine oxidase [flavin-containing] B (Homo sapiens): `IC50 = 0.912 nM` | pChEMBL=9.04 | `CHEMBL1137393` (PMID:17034132)
- `CHEMBL2993` Amine oxidase [flavin-containing] B (Rattus norvegicus): `IC50 = 2.818 nM` | pChEMBL=8.55 | `CHEMBL1137393` (PMID:17034132)
- `CHEMBL2039` Amine oxidase [flavin-containing] B (Homo sapiens): `IC50 = 5.03 nM` | pChEMBL=8.30 | `CHEMBL3862011` (PMID:27692996)
- `CHEMBL1951` Amine oxidase [flavin-containing] A (Homo sapiens): `IC50 > 100000.0 nM` | pChEMBL=- | `CHEMBL3862011` (PMID:27692996)
- `CHEMBL376` Rattus norvegicus (Rattus norvegicus): `Survival = 107.73 %` | pChEMBL=- | `CHEMBL3862011` (PMID:27692996)
- `CHEMBL376` Rattus norvegicus (Rattus norvegicus): `Survival = 109.3 %` | pChEMBL=- | `CHEMBL3862011` (PMID:27692996)
- `CHEMBL612545` Unchecked (None): `Ratio IC50 > 19881.0` | pChEMBL=- | `CHEMBL3862011` (PMID:27692996)
- `CHEMBL3879801` NON-PROTEIN TARGET (None): `Survival = 129.93 %` | pChEMBL=- | `CHEMBL3862011` (PMID:27692996)
- `CHEMBL3879801` NON-PROTEIN TARGET (None): `Survival = 115.42 %` | pChEMBL=- | `CHEMBL3862011` (PMID:27692996)
- `CHEMBL3358` Amine oxidase [flavin-containing] A (Rattus norvegicus): `IC50 = 575.0 nM` | pChEMBL=6.24 | `CHEMBL3862011` (PMID:27692996)
- `CHEMBL2993` Amine oxidase [flavin-containing] B (Rattus norvegicus): `IC50 = 3.0 nM` | pChEMBL=8.52 | `CHEMBL3862011` (PMID:27692996)
- *(Showing first 16 of 18 total ChEMBL bioactivity records; remaining rows are confirmatory/qHTS assays in `CHEMBL108697`.)*

### Source ChEMBL Documents
- `CHEMBL1133545` (PMID:11123983, 2000 J Med Chem): Inhibition of monoamine oxidases by functionalized coumarin derivatives: biological activities, QSARs, and 3D-QSARs.
- `CHEMBL1134601` (PMID:11543689, 2001 J Med Chem): Coumarins derivatives as dual inhibitors of acetylcholinesterase and monoamine oxidase.
- `CHEMBL1137393` (PMID:17034132, 2006 J Med Chem): Impact of species-dependent differences on screening, design, and development of MAO B inhibitors.
- `CHEMBL3862011` (PMID:27692996, 2016 Bioorg Med Chem): Neuroprotective effects of benzyloxy substituted small molecule monoamine oxidase B inhibitors in Parkinson's disease.
- `CHEMBL5244208` (PMID:29335210, 2018 Eur J Med Chem): Privileged scaffolds as MAO inhibitors: Retrospect and prospects.