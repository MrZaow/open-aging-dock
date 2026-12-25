<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL108928 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Cmax Safety Audit: `15pgdh_CHEMBL108928` (`CHEMBL108928`)

**Target:** `15pgdh` | **Verdict:** `PK_SAFETY_BLOCK` | **Class:** 7-(3,5-Difluorobenzyloxy)-3,4-dimethylcoumarin MAO-B inhibitor

### Executive Rationale
Low-nanomolar MAO-B inhibition (rat MAO-B IC50 = 3.02 nM, pChEMBL 8.52; MAO-A IC50 = 676.08 nM; PMID:11123983, PMID:11543689), human AChE IC50 = 3000.0 nM (PMID:29335210), and RDKit Brenk alert `cumarine`.
No human clinical trials, FDA drug labels/adverse events, or human PK parameters (`Cmax`, `fu`, `%F`, `t1/2`, `Vd`, `CL`) exist for `CHEMBL108928`.

### Human PK & Regulatory Coverage (Live HTTP Queries)
- **ChEMBL (`CHEMBL108928`):** `pref_name=None`, `max_phase=None`, `oral=False`, `first_approval=None`, mechanisms=0, indications=0
- **PubChem PUG-REST (InChIKey `OGKOZFQYRRVLDS-UHFFFAOYSA-N`):** CID(s) `12012049`
- **ClinicalTrials.gov v2:** 0 studies matching `CHEMBL108928` (0 human trials)
- **EuropePMC:** 0 direct hits for `"CHEMBL108928"` (0 human PK / Cmax studies)
- **OpenFDA (`label` / `event`):** 0 labels / 0 FAERS events
- **Human PK Parameters (`Cmax`, `fu`, `%F`):** 0 human values available (preclinical compound).

### RDKit Physicochemical & Structural Alert Profile
- **Canonical SMILES:** `Cc1c(C)c2ccc(OCc3cc(F)cc(F)c3)cc2oc1=O`
- **MW:** 316.3 Da | **ALogP:** 4.27 | **TPSA:** 39.44 A^2
- **HBD / HBA:** 0 / 3 | **RotB:** 3 | **Rings (Arom):** 3 (3) | **Fsp3:** 0.167
- **Lipinski Ro5 violations:** 0 | **QED:** 0.6776
- **PAINS alerts:** None | **Brenk alerts:** cumarine | **MPTP-like scaffold:** No

### Verified ChEMBL Bioactivities (6 records)
- `CHEMBL3358` Amine oxidase [flavin-containing] A (Rattus norvegicus): `IC50 = 676.08 nM` | pChEMBL=6.17 | `CHEMBL1133545` (PMID:11123983)
- `CHEMBL2993` Amine oxidase [flavin-containing] B (Rattus norvegicus): `IC50 = 3.02 nM` | pChEMBL=8.52 | `CHEMBL1133545` (PMID:11123983)
- `CHEMBL4078` Acetylcholinesterase (Electrophorus electricus): `pKinc = 4.73` | pChEMBL=- | `CHEMBL1134601` (PMID:11543689)
- `CHEMBL3358` Amine oxidase [flavin-containing] A (Rattus norvegicus): `IC50 = 676.08 nM` | pChEMBL=6.17 | `CHEMBL1134601` (PMID:11543689)
- `CHEMBL2993` Amine oxidase [flavin-containing] B (Rattus norvegicus): `IC50 = 3.02 nM` | pChEMBL=8.52 | `CHEMBL1134601` (PMID:11543689)
- `CHEMBL220` Acetylcholinesterase (Homo sapiens): `IC50 = 3000.0 nM` | pChEMBL=5.52 | `CHEMBL5244208` (PMID:29335210)

### Source ChEMBL Documents
- `CHEMBL1133545` (PMID:11123983, 2000 J Med Chem): Inhibition of monoamine oxidases by functionalized coumarin derivatives: biological activities, QSARs, and 3D-QSARs.
- `CHEMBL1134601` (PMID:11543689, 2001 J Med Chem): Coumarins derivatives as dual inhibitors of acetylcholinesterase and monoamine oxidase.
- `CHEMBL5244208` (PMID:29335210, 2018 Eur J Med Chem): Privileged scaffolds as MAO inhibitors: Retrospect and prospects.