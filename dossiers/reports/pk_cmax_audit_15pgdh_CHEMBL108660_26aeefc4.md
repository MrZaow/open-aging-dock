<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL108660 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Cmax Safety Audit: `15pgdh_CHEMBL108660` (`CHEMBL108660`)

**Target:** `15pgdh` | **Verdict:** `PK_SAFETY_BLOCK` | **Class:** 7-Benzyloxy-4-methylcoumarin (CAS 24416-78-2, PubChem CID 728520)

### Executive Rationale
Potent human MAO-B inhibition (IC50 = 1.585 nM, pChEMBL 8.80 in PMID:17034132; IC50 = 2.0 nM, pChEMBL 8.70 in PMID:27744252; rat MAO-B IC50 = 18.2 nM in PMID:11123983), human MAO-A IC50 = 2620.0 nM, broad micromolar qHTS bioactivity profile (45 ChEMBL rows including HEK293 genotoxicity qHTS potency 14575.0 nM), and RDKit Brenk alert `cumarine`.
No human clinical trials, FDA drug labels/adverse events, or human PK parameters (`Cmax`, `fu`, `%F`, `t1/2`, `Vd`, `CL`) exist for `CHEMBL108660`.

### Human PK & Regulatory Coverage (Live HTTP Queries)
- **ChEMBL (`CHEMBL108660`):** `pref_name=None`, `max_phase=None`, `oral=False`, `first_approval=None`, mechanisms=0, indications=0
- **PubChem PUG-REST (InChIKey `RTORNQDWFDEDPT-UHFFFAOYSA-N`):** CID(s) `728520`
- **ClinicalTrials.gov v2:** 0 studies matching `CHEMBL108660` (0 human trials)
- **EuropePMC:** 0 direct hits for `"CHEMBL108660"` (0 human PK / Cmax studies)
- **OpenFDA (`label` / `event`):** 0 labels / 0 FAERS events
- **Human PK Parameters (`Cmax`, `fu`, `%F`):** 0 human values available (preclinical compound).

### RDKit Physicochemical & Structural Alert Profile
- **Canonical SMILES:** `Cc1cc(=O)oc2cc(OCc3ccccc3)ccc12`
- **MW:** 266.3 Da | **ALogP:** 3.68 | **TPSA:** 39.44 A^2
- **HBD / HBA:** 0 / 3 | **RotB:** 3 | **Rings (Arom):** 3 (3) | **Fsp3:** 0.118
- **Lipinski Ro5 violations:** 0 | **QED:** 0.6788
- **PAINS alerts:** None | **Brenk alerts:** cumarine | **MPTP-like scaffold:** No

### Verified ChEMBL Bioactivities (45 records)
- `CHEMBL3358` Amine oxidase [flavin-containing] A (Rattus norvegicus): `IC50 = 1949.84 nM` | pChEMBL=5.71 | `CHEMBL1133545` (PMID:11123983)
- `CHEMBL2993` Amine oxidase [flavin-containing] B (Rattus norvegicus): `IC50 = 18.2 nM` | pChEMBL=7.74 | `CHEMBL1133545` (PMID:11123983)
- `CHEMBL4078` Acetylcholinesterase (Electrophorus electricus): `pKinc = 4.51` | pChEMBL=- | `CHEMBL1134601` (PMID:11543689)
- `CHEMBL3358` Amine oxidase [flavin-containing] A (Rattus norvegicus): `IC50 = 1949.84 nM` | pChEMBL=5.71 | `CHEMBL1134601` (PMID:11543689)
- `CHEMBL2993` Amine oxidase [flavin-containing] B (Rattus norvegicus): `IC50 = 18.2 nM` | pChEMBL=7.74 | `CHEMBL1134601` (PMID:11543689)
- `CHEMBL2039` Amine oxidase [flavin-containing] B (Homo sapiens): `IC50 = 1.585 nM` | pChEMBL=8.80 | `CHEMBL1137393` (PMID:17034132)
- `CHEMBL2993` Amine oxidase [flavin-containing] B (Rattus norvegicus): `IC50 = 18.2 nM` | pChEMBL=7.74 | `CHEMBL1137393` (PMID:17034132)
- `CHEMBL612545` Unchecked (None): `IC50 > 100000.0 nM` | pChEMBL=- | `CHEMBL1152954` (PMID:19477652)
- `CHEMBL1615322` microRNA 21 (Homo sapiens): `Potency = 1849.3 nM` | pChEMBL=5.73 | `CHEMBL1201862` (no PMID)
- `CHEMBL1293294` Ras-related protein Rab-9A (Homo sapiens): `Potency = 5011.9 nM` | pChEMBL=5.30 | `CHEMBL1201862` (no PMID)
- `CHEMBL612545` Unchecked (None): `Potency = 290.9 nM` | pChEMBL=6.54 | `CHEMBL1201862` (no PMID)
- `CHEMBL1293303` Nonstructural protein 1 (Influenza A virus): `Potency = 7079.5 nM` | pChEMBL=5.15 | `CHEMBL1201862` (no PMID)
- `CHEMBL1293277` NPC intracellular cholesterol transporter 1 (Homo sapiens): `Potency = 1995.3 nM` | pChEMBL=5.70 | `CHEMBL1201862` (no PMID)
- `CHEMBL1615322` microRNA 21 (Homo sapiens): `Potency = 1849.3 nM` | pChEMBL=5.73 | `CHEMBL1201862` (no PMID)
- `CHEMBL2179` Lysosomal acid glucosylceramidase (Homo sapiens): `Potency 28183.8 nM` | pChEMBL=- | `CHEMBL1201862` (no PMID)
- `CHEMBL1075094` Nuclear factor erythroid 2-related factor 2 (Homo sapiens): `Potency 8199.5 nM` | pChEMBL=- | `CHEMBL1201862` (no PMID)
- *(Showing first 16 of 45 total ChEMBL bioactivity records; remaining rows are confirmatory/qHTS assays in `CHEMBL108660`.)*

### Source ChEMBL Documents
- `CHEMBL1133545` (PMID:11123983, 2000 J Med Chem): Inhibition of monoamine oxidases by functionalized coumarin derivatives: biological activities, QSARs, and 3D-QSARs.
- `CHEMBL1134601` (PMID:11543689, 2001 J Med Chem): Coumarins derivatives as dual inhibitors of acetylcholinesterase and monoamine oxidase.
- `CHEMBL1137393` (PMID:17034132, 2006 J Med Chem): Impact of species-dependent differences on screening, design, and development of MAO B inhibitors.
- `CHEMBL1152954` (PMID:19477652, 2009 Bioorg Med Chem): Discovery, characterization and comparison of inhibitors of Bacillus anthracis and Staphylococcus aureus replicative DNA helicases.
- `CHEMBL1201862` (PMID:None, - ): PubChem BioAssay data set
- `CHEMBL3739313` (PMID:None, 2015 Medchemcomm): 4-Methylcoumarins with cytotoxic activity against T24 and RT4 human bladder cancer cell lines
- `CHEMBL3860076` (PMID:27658793, 2016 Bioorg Med Chem): New inhibitors of tyrosyl-DNA phosphodiesterase I (Tdp 1) combining 7-hydroxycoumarin and monoterpenoid moieties.
- `CHEMBL4041499` (PMID:27744252, 2017 Eur J Med Chem): Synthesis and evaluation of 7-substituted coumarin derivatives as multimodal monoamine oxidase-B and cholinesterase inhibitors for the treatment of Alzheimer's disease.
- `CHEMBL4495564` (PMID:None, 2020 ): Identification of inhibitors of SARS-Cov2 M-Pro enzymatic activity using a small molecule repurposing screen
- `CHEMBL4495565` (PMID:None, 2020 ): Cytopathic SARS-Cov2 screening on VERO-E6 cells in a large repurposing effort