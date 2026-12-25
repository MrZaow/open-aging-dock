<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL106891 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Cmax Safety Audit: `15pgdh_CHEMBL106891` (`CHEMBL106891`)

**Target:** `15pgdh` | **Verdict:** `PK_SAFETY_BLOCK` | **Class:** Phthalimide-N-benzylpiperidine AChE inhibitor (AChE-IN-103, CAS 113027-75-1)

### Executive Rationale
Potent multi-species acetylcholinesterase (AChE) inhibition including human AChE IC50 = 80.0 nM (PMID:20053484), mouse/rat AChE IC50 = 29.99-30.0 nM (PMID:1469686, PMID:7932538, PMID:8558505), electric eel IC50 = 13.2 nM (PMID:38911155), plus RDKit Brenk alert `phthalimide`.
No human clinical trials, FDA drug labels/adverse events, or human PK parameters (`Cmax`, `fu`, `%F`, `t1/2`, `Vd`, `CL`) exist for `CHEMBL106891`.

### Human PK & Regulatory Coverage (Live HTTP Queries)
- **ChEMBL (`CHEMBL106891`):** `pref_name=None`, `max_phase=None`, `oral=False`, `first_approval=None`, mechanisms=0, indications=0
- **PubChem PUG-REST (InChIKey `CRPBEXXXEBUOEC-UHFFFAOYSA-N`):** CID(s) `9997900`
- **ClinicalTrials.gov v2:** 0 studies matching `CHEMBL106891` (0 human trials)
- **EuropePMC:** 0 direct hits for `"CHEMBL106891"` (0 human PK / Cmax studies)
- **OpenFDA (`label` / `event`):** 0 labels / 0 FAERS events
- **Human PK Parameters (`Cmax`, `fu`, `%F`):** 0 human values available (preclinical compound).

### RDKit Physicochemical & Structural Alert Profile
- **Canonical SMILES:** `O=C1c2ccccc2C(=O)N1CCC1CCN(Cc2ccccc2)CC1`
- **MW:** 348.45 Da | **ALogP:** 3.58 | **TPSA:** 40.62 A^2
- **HBD / HBA:** 0 / 3 | **RotB:** 5 | **Rings (Arom):** 4 (2) | **Fsp3:** 0.364
- **Lipinski Ro5 violations:** 0 | **QED:** 0.7756
- **PAINS alerts:** None | **Brenk alerts:** phthalimide | **MPTP-like scaffold:** No

### Verified ChEMBL Bioactivities (5 records)
- `CHEMBL3198` Acetylcholinesterase (Mus musculus): `IC50 = 29.99 nM` | pChEMBL=7.52 | `CHEMBL1129655` (PMID:8558505)
- `CHEMBL3198` Acetylcholinesterase (Mus musculus): `IC50 = 30.0 nM` | pChEMBL=7.52 | `CHEMBL1126101` (PMID:1469686)
- `CHEMBL3199` Acetylcholinesterase (Rattus norvegicus): `IC50 = 30.0 nM` | pChEMBL=7.52 | `CHEMBL1127728` (PMID:7932538)
- `CHEMBL220` Acetylcholinesterase (Homo sapiens): `IC50 = 80.0 nM` | pChEMBL=7.10 | `CHEMBL1155460` (PMID:20053484)
- `CHEMBL4078` Acetylcholinesterase (Electrophorus electricus): `IC50 = 13.2 nM` | pChEMBL=7.88 | `CHEMBL5537214` (PMID:38911155)

### Source ChEMBL Documents
- `CHEMBL1126101` (PMID:1469686, 1992 J Med Chem): Synthesis and structure-activity relationships of acetylcholinesterase inhibitors: 1-benzyl-4-(2-phthalimidoethyl)piperidine and related derivatives.
- `CHEMBL1127728` (PMID:7932538, 1994 J Med Chem): Docking analysis of a series of benzylamino acetylcholinesterase inhibitors with a phthalimide, benzoyl, or indanone moiety.
- `CHEMBL1129655` (PMID:8558505, 1996 J Med Chem): A comparative molecular field analysis study of N-benzylpiperidines as acetylcholinesterase inhibitors.
- `CHEMBL1155460` (PMID:20053484, 2010 Eur J Med Chem): Prediction of acetylcholinesterase inhibitors and characterization of correlative molecular descriptors by machine learning methods.
- `CHEMBL5537214` (PMID:38911155, 2024 RSC Med Chem): Amine-containing donepezil analogues as potent acetylcholinesterase inhibitors with increased polarity.