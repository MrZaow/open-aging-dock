<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL109018 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Cmax Safety Audit: `15pgdh_CHEMBL109018` (`CHEMBL109018`)

**Target:** `15pgdh` | **Verdict:** `PK_SAFETY_BLOCK` | **Class:** 7-(3-Chlorobenzyloxy)-3,4-dimethylcoumarin MAO-B inhibitor

### Executive Rationale
Low-nanomolar human MAO-B inhibition (IC50 = 2.138 nM, pChEMBL 8.67 in PMID:17034132; IC50 = 3.31 nM in PMID:18181565; rat MAO-B IC50 = 3.311 nM in PMID:11123983), human MAO-A IC50 = 1120.0 nM, human AChE IC50 = 3000.0-3390.0 nM, and RDKit Brenk alert `cumarine`.
No human clinical trials, FDA drug labels/adverse events, or human PK parameters (`Cmax`, `fu`, `%F`, `t1/2`, `Vd`, `CL`) exist for `CHEMBL109018`.

### Human PK & Regulatory Coverage (Live HTTP Queries)
- **ChEMBL (`CHEMBL109018`):** `pref_name=None`, `max_phase=None`, `oral=False`, `first_approval=None`, mechanisms=0, indications=0
- **PubChem PUG-REST (InChIKey `QYAGHNCHSVGMMO-UHFFFAOYSA-N`):** CID(s) `882744`
- **ClinicalTrials.gov v2:** 0 studies matching `CHEMBL109018` (0 human trials)
- **EuropePMC:** 0 direct hits for `"CHEMBL109018"` (0 human PK / Cmax studies)
- **OpenFDA (`label` / `event`):** 0 labels / 0 FAERS events
- **Human PK Parameters (`Cmax`, `fu`, `%F`):** 0 human values available (preclinical compound).

### RDKit Physicochemical & Structural Alert Profile
- **Canonical SMILES:** `Cc1c(C)c2ccc(OCc3cccc(Cl)c3)cc2oc1=O`
- **MW:** 314.77 Da | **ALogP:** 4.64 | **TPSA:** 39.44 A^2
- **HBD / HBA:** 0 / 3 | **RotB:** 3 | **Rings (Arom):** 3 (3) | **Fsp3:** 0.167
- **Lipinski Ro5 violations:** 0 | **QED:** 0.661
- **PAINS alerts:** None | **Brenk alerts:** cumarine | **MPTP-like scaffold:** No

### Verified ChEMBL Bioactivities (13 records)
- `CHEMBL3358` Amine oxidase [flavin-containing] A (Rattus norvegicus): `IC50 = 1122.02 nM` | pChEMBL=5.95 | `CHEMBL1133545` (PMID:11123983)
- `CHEMBL2993` Amine oxidase [flavin-containing] B (Rattus norvegicus): `IC50 = 3.311 nM` | pChEMBL=8.48 | `CHEMBL1133545` (PMID:11123983)
- `CHEMBL4078` Acetylcholinesterase (Electrophorus electricus): `pKinc = 5.47` | pChEMBL=- | `CHEMBL1134601` (PMID:11543689)
- `CHEMBL3358` Amine oxidase [flavin-containing] A (Rattus norvegicus): `IC50 = 1122.02 nM` | pChEMBL=5.95 | `CHEMBL1134601` (PMID:11543689)
- `CHEMBL2993` Amine oxidase [flavin-containing] B (Rattus norvegicus): `IC50 = 3.311 nM` | pChEMBL=8.48 | `CHEMBL1134601` (PMID:11543689)
- `CHEMBL2039` Amine oxidase [flavin-containing] B (Homo sapiens): `IC50 = 2.138 nM` | pChEMBL=8.67 | `CHEMBL1137393` (PMID:17034132)
- `CHEMBL2993` Amine oxidase [flavin-containing] B (Rattus norvegicus): `IC50 = 3.311 nM` | pChEMBL=8.48 | `CHEMBL1137393` (PMID:17034132)
- `CHEMBL220` Acetylcholinesterase (Homo sapiens): `IC50 = 3390.0 nM` | pChEMBL=5.47 | `CHEMBL1141467` (PMID:18181565)
- `CHEMBL1951` Amine oxidase [flavin-containing] A (Homo sapiens): `IC50 = 1120.0 nM` | pChEMBL=5.95 | `CHEMBL1141467` (PMID:18181565)
- `CHEMBL2039` Amine oxidase [flavin-containing] B (Homo sapiens): `IC50 = 3.31 nM` | pChEMBL=8.48 | `CHEMBL1141467` (PMID:18181565)
- `CHEMBL612545` Unchecked (None): `Ki = 3388.44 nM` | pChEMBL=5.47 | `CHEMBL1938328` (PMID:22257528)
- `CHEMBL612545` Unchecked (None): `IC50 = 1122.02 nM` | pChEMBL=5.95 | `CHEMBL1938328` (PMID:22257528)
- `CHEMBL220` Acetylcholinesterase (Homo sapiens): `IC50 = 3000.0 nM` | pChEMBL=5.52 | `CHEMBL5244208` (PMID:29335210)

### Source ChEMBL Documents
- `CHEMBL1133545` (PMID:11123983, 2000 J Med Chem): Inhibition of monoamine oxidases by functionalized coumarin derivatives: biological activities, QSARs, and 3D-QSARs.
- `CHEMBL1134601` (PMID:11543689, 2001 J Med Chem): Coumarins derivatives as dual inhibitors of acetylcholinesterase and monoamine oxidase.
- `CHEMBL1137393` (PMID:17034132, 2006 J Med Chem): Impact of species-dependent differences on screening, design, and development of MAO B inhibitors.
- `CHEMBL1141467` (PMID:18181565, 2008 J Med Chem): Multi-target-directed ligands to combat neurodegenerative diseases.
- `CHEMBL1938328` (PMID:22257528, 2012 Bioorg Med Chem): A review on coumarins as acetylcholinesterase inhibitors for Alzheimer's disease.
- `CHEMBL5244208` (PMID:29335210, 2018 Eur J Med Chem): Privileged scaffolds as MAO inhibitors: Retrospect and prospects.