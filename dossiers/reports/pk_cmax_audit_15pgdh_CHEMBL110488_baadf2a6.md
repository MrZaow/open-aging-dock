<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL110488 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Cmax Safety Audit: `15pgdh_CHEMBL110488` (`CHEMBL110488`)

**Target:** `15pgdh` | **Verdict:** `PK_SAFETY_BLOCK` | **Class:** 4-Phenyl-1,2,3,6-tetrahydropyridine (MPTP-scaffold) pyridinyl-butynyl D2 ligand

### Executive Rationale
MPTP-like 4-phenyl-1,2,3,6-tetrahydropyridine neurotoxicophore scaffold, RDKit Brenk alert `triple_bond`, rat D(2) receptor affinity (Ki = 134.9-136.0 nM, pChEMBL 6.87; PMID:8759640, PMID:15808487), and in vivo CNS locomotor suppression (mouse ED50 = 2.1 mg/kg i.p., rat ED50 = 15.8 mg/kg p.o.).
No human clinical trials, FDA drug labels/adverse events, or human PK parameters (`Cmax`, `fu`, `%F`, `t1/2`, `Vd`, `CL`) exist for `CHEMBL110488`.

### Human PK & Regulatory Coverage (Live HTTP Queries)
- **ChEMBL (`CHEMBL110488`):** `pref_name=None`, `max_phase=None`, `oral=False`, `first_approval=None`, mechanisms=0, indications=0
- **PubChem PUG-REST (InChIKey `ODQASWLALUMZKF-UHFFFAOYSA-N`):** CID(s) `10565311`
- **ClinicalTrials.gov v2:** 0 studies matching `CHEMBL110488` (0 human trials)
- **EuropePMC:** 0 direct hits for `"CHEMBL110488"` (0 human PK / Cmax studies)
- **OpenFDA (`label` / `event`):** 0 labels / 0 FAERS events
- **Human PK Parameters (`Cmax`, `fu`, `%F`):** 0 human values available (preclinical compound).

### RDKit Physicochemical & Structural Alert Profile
- **Canonical SMILES:** `C(#Cc1ccccn1)CCN1CC=C(c2ccccc2)CC1`
- **MW:** 288.39 Da | **ALogP:** 3.61 | **TPSA:** 16.13 A^2
- **HBD / HBA:** 0 / 2 | **RotB:** 3 | **Rings (Arom):** 3 (2) | **Fsp3:** 0.25
- **Lipinski Ro5 violations:** 0 | **QED:** 0.8021
- **PAINS alerts:** None | **Brenk alerts:** triple_bond | **MPTP-like scaffold:** YES (4-aryl-1,2,3,6-tetrahydropyridine match)

### Verified ChEMBL Bioactivities (4 records)
- `CHEMBL339` D(2) dopamine receptor (Rattus norvegicus): `Ki = 136.0 nM` | pChEMBL=6.87 | `CHEMBL1129267` (PMID:8759640)
- `CHEMBL375` Mus musculus (Mus musculus): `ED50 = 2.1 mg.kg-1` | pChEMBL=- | `CHEMBL1129267` (PMID:8759640)
- `CHEMBL376` Rattus norvegicus (Rattus norvegicus): `ED50 = 15.8 mg.kg-1` | pChEMBL=- | `CHEMBL1129267` (PMID:8759640)
- `CHEMBL339` D(2) dopamine receptor (Rattus norvegicus): `Ki = 134.9 nM` | pChEMBL=6.87 | `CHEMBL1143544` (PMID:15808487)

### Source ChEMBL Documents
- `CHEMBL1129267` (PMID:8759640, 1996 J Med Chem): Aryl 1-but-3-ynyl-4-phenyl-1,2,3,6-tetrahydropyridines as potential antipsychotic agents: synthesis and structure-activity relationships.
- `CHEMBL1143544` (PMID:15808487, 2005 Bioorg Med Chem Lett): The role of QSAR in dopamine interactions.