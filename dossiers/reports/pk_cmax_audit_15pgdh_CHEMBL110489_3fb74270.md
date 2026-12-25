<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL110489 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Cmax Safety Audit: `15pgdh_CHEMBL110489` (`CHEMBL110489`)

**Target:** `15pgdh` | **Verdict:** `PK_SAFETY_BLOCK` | **Class:** 4-Phenyl-1,2,3,6-tetrahydropyridine (MPTP-scaffold) 4-pyridinyl-butynyl D2/D3 agonist

### Executive Rationale
Low-nanomolar human D(2) mitogenesis agonist activity (EC50 = 1.0 nM, Max effect 77.0%, pChEMBL 9.00), rat D(2) Ki = 4.1 nM ([3H]NPA) / 32.0-32.36 nM ([3H]spiperone), human D(3) Ki = 6.5 nM, rat alpha-1 adrenergic Ki = 25.8 nM, potent in vivo CNS suppression (mouse ED50 = 0.1 mg/kg i.p., rat ED50 = 4.4 mg/kg p.o., 93% decrease in DA neuron firing at 2.5 mg/kg i.p.; PMID:8759640, PMID:15808487), MPTP-like tetrahydropyridine scaffold, and RDKit Brenk alert `triple_bond`.
No human clinical trials, FDA drug labels/adverse events, or human PK parameters (`Cmax`, `fu`, `%F`, `t1/2`, `Vd`, `CL`) exist for `CHEMBL110489`.

### Human PK & Regulatory Coverage (Live HTTP Queries)
- **ChEMBL (`CHEMBL110489`):** `pref_name=None`, `max_phase=None`, `oral=False`, `first_approval=None`, mechanisms=0, indications=0
- **PubChem PUG-REST (InChIKey `VPUYNZMAEQVXFX-UHFFFAOYSA-N`):** CID(s) `10684789`
- **ClinicalTrials.gov v2:** 0 studies matching `CHEMBL110489` (0 human trials)
- **EuropePMC:** 0 direct hits for `"CHEMBL110489"` (0 human PK / Cmax studies)
- **OpenFDA (`label` / `event`):** 0 labels / 0 FAERS events
- **Human PK Parameters (`Cmax`, `fu`, `%F`):** 0 human values available (preclinical compound).

### RDKit Physicochemical & Structural Alert Profile
- **Canonical SMILES:** `C(#Cc1ccncc1)CCN1CC=C(c2ccccc2)CC1`
- **MW:** 288.39 Da | **ALogP:** 3.61 | **TPSA:** 16.13 A^2
- **HBD / HBA:** 0 / 2 | **RotB:** 3 | **Rings (Arom):** 3 (2) | **Fsp3:** 0.25
- **Lipinski Ro5 violations:** 0 | **QED:** 0.8021
- **PAINS alerts:** None | **Brenk alerts:** triple_bond | **MPTP-like scaffold:** YES (4-aryl-1,2,3,6-tetrahydropyridine match)

### Verified ChEMBL Bioactivities (15 records)
- `CHEMBL339` D(2) dopamine receptor (Rattus norvegicus): `Ki = 32.0 nM` | pChEMBL=7.50 | `CHEMBL1129267` (PMID:8759640)
- `CHEMBL375` Mus musculus (Mus musculus): `ED50 = 0.1 mg.kg-1` | pChEMBL=- | `CHEMBL1129267` (PMID:8759640)
- `CHEMBL376` Rattus norvegicus (Rattus norvegicus): `ED50 = 4.4 mg.kg-1` | pChEMBL=- | `CHEMBL1129267` (PMID:8759640)
- `CHEMBL339` D(2) dopamine receptor (Rattus norvegicus): `Ki = 4.1 nM` | pChEMBL=8.39 | `CHEMBL1129267` (PMID:8759640)
- `CHEMBL234` D(3) dopamine receptor (Homo sapiens): `Ki = 6.5 nM` | pChEMBL=8.19 | `CHEMBL1129267` (PMID:8759640)
- `CHEMBL219` D(4) dopamine receptor (Homo sapiens): `Ki = 570.0 nM` | pChEMBL=6.24 | `CHEMBL1129267` (PMID:8759640)
- `CHEMBL273` 5-hydroxytryptamine receptor 1A (Rattus norvegicus): `Ki = 593.0 nM` | pChEMBL=6.23 | `CHEMBL1129267` (PMID:8759640)
- `CHEMBL1907610` Adrenergic receptor alpha-1 (Rattus norvegicus): `Ki = 25.8 nM` | pChEMBL=7.59 | `CHEMBL1129267` (PMID:8759640)
- `CHEMBL217` D(2) dopamine receptor (Homo sapiens): `Max effect = 77.0 %` | pChEMBL=- | `CHEMBL1129267` (PMID:8759640)
- `CHEMBL217` D(2) dopamine receptor (Homo sapiens): `EC50 = 1.0 nM` | pChEMBL=9.00 | `CHEMBL1129267` (PMID:8759640)
- `CHEMBL376` Rattus norvegicus (Rattus norvegicus): `Decrease = 79.0 %` | pChEMBL=- | `CHEMBL1129267` (PMID:8759640)
- `CHEMBL376` Rattus norvegicus (Rattus norvegicus): `Decrease = 93.0 %` | pChEMBL=- | `CHEMBL1129267` (PMID:8759640)
- `CHEMBL614874` Monkey (Cercopithecidae): `ED50 = 11.9 mg.kg-1` | pChEMBL=- | `CHEMBL1129267` (PMID:8759640)
- `CHEMBL339` D(2) dopamine receptor (Rattus norvegicus): `Ki = 32.36 nM` | pChEMBL=7.49 | `CHEMBL1143544` (PMID:15808487)
- `CHEMBL219` D(4) dopamine receptor (Homo sapiens): `Ki = 575.44 nM` | pChEMBL=6.24 | `CHEMBL1143544` (PMID:15808487)

### Source ChEMBL Documents
- `CHEMBL1129267` (PMID:8759640, 1996 J Med Chem): Aryl 1-but-3-ynyl-4-phenyl-1,2,3,6-tetrahydropyridines as potential antipsychotic agents: synthesis and structure-activity relationships.
- `CHEMBL1143544` (PMID:15808487, 2005 Bioorg Med Chem Lett): The role of QSAR in dopamine interactions.