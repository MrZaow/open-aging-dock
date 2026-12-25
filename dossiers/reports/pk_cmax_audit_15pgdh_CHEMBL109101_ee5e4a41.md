<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL109101 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Cmax Safety Audit: `15pgdh_CHEMBL109101` (`CHEMBL109101`)

**Target:** `15pgdh` | **Verdict:** `PK_SAFETY_BLOCK` | **Class:** 4-Phenyl-1,2,3,6-tetrahydropyridine (MPTP-scaffold) butynyl-aminopyridine D2/D3 ligand

### Executive Rationale
Low-nanomolar multi-receptor CNS off-targets (human D2 mitogenesis EC50 = 1.3 nM, rat D2 Ki = 1.9 nM, human D3 Ki = 2.6 nM, rat alpha-1 Ki = 57.5 nM, rat 5-HT1A Ki = 69.0 nM), potent in vivo CNS suppression (mouse LMA ED50 = 0.15 mg/kg i.p., rat LMA ED50 = 1.7 mg/kg p.o., monkey conditioned avoidance ED50 = 0.43 mg/kg p.o., 100% decrease in DA neuron firing at 2.5 mg/kg i.p.; PMID:8759640, PMID:15808487), MPTP-like tetrahydropyridine scaffold, and RDKit Brenk alert `triple_bond`.
No human clinical trials, FDA drug labels/adverse events, or human PK parameters (`Cmax`, `fu`, `%F`, `t1/2`, `Vd`, `CL`) exist for `CHEMBL109101`.

### Human PK & Regulatory Coverage (Live HTTP Queries)
- **ChEMBL (`CHEMBL109101`):** `pref_name=None`, `max_phase=None`, `oral=False`, `first_approval=None`, mechanisms=0, indications=0
- **PubChem PUG-REST (InChIKey `LPLZFZAIOWVRTJ-UHFFFAOYSA-N`):** CID(s) `10086348`
- **ClinicalTrials.gov v2:** 0 studies matching `CHEMBL109101` (0 human trials)
- **EuropePMC:** 0 direct hits for `"CHEMBL109101"` (0 human PK / Cmax studies)
- **OpenFDA (`label` / `event`):** 0 labels / 0 FAERS events
- **Human PK Parameters (`Cmax`, `fu`, `%F`):** 0 human values available (preclinical compound).

### RDKit Physicochemical & Structural Alert Profile
- **Canonical SMILES:** `Nc1ccc(C#CCCN2CC=C(c3ccccc3)CC2)nc1`
- **MW:** 303.41 Da | **ALogP:** 3.19 | **TPSA:** 42.15 A^2
- **HBD / HBA:** 1 / 3 | **RotB:** 3 | **Rings (Arom):** 3 (2) | **Fsp3:** 0.25
- **Lipinski Ro5 violations:** 0 | **QED:** 0.8855
- **PAINS alerts:** None | **Brenk alerts:** triple_bond | **MPTP-like scaffold:** YES (4-aryl-1,2,3,6-tetrahydropyridine match)

### Verified ChEMBL Bioactivities (16 records)
- `CHEMBL339` D(2) dopamine receptor (Rattus norvegicus): `Ki = 63.0 nM` | pChEMBL=7.20 | `CHEMBL1129267` (PMID:8759640)
- `CHEMBL375` Mus musculus (Mus musculus): `ED50 = 0.15 mg.kg-1` | pChEMBL=- | `CHEMBL1129267` (PMID:8759640)
- `CHEMBL376` Rattus norvegicus (Rattus norvegicus): `ED50 = 1.7 mg.kg-1` | pChEMBL=- | `CHEMBL1129267` (PMID:8759640)
- `CHEMBL265` D(1A) dopamine receptor (Rattus norvegicus): `Ki > 10000.0 nM` | pChEMBL=- | `CHEMBL1129267` (PMID:8759640)
- `CHEMBL339` D(2) dopamine receptor (Rattus norvegicus): `Ki = 1.9 nM` | pChEMBL=8.72 | `CHEMBL1129267` (PMID:8759640)
- `CHEMBL234` D(3) dopamine receptor (Homo sapiens): `Ki = 2.6 nM` | pChEMBL=8.59 | `CHEMBL1129267` (PMID:8759640)
- `CHEMBL219` D(4) dopamine receptor (Homo sapiens): `Ki = 371.0 nM` | pChEMBL=6.43 | `CHEMBL1129267` (PMID:8759640)
- `CHEMBL273` 5-hydroxytryptamine receptor 1A (Rattus norvegicus): `Ki = 69.0 nM` | pChEMBL=7.16 | `CHEMBL1129267` (PMID:8759640)
- `CHEMBL1907610` Adrenergic receptor alpha-1 (Rattus norvegicus): `Ki = 57.5 nM` | pChEMBL=7.24 | `CHEMBL1129267` (PMID:8759640)
- `CHEMBL217` D(2) dopamine receptor (Homo sapiens): `Max effect = 85.0 %` | pChEMBL=- | `CHEMBL1129267` (PMID:8759640)
- `CHEMBL217` D(2) dopamine receptor (Homo sapiens): `EC50 = 1.3 nM` | pChEMBL=8.89 | `CHEMBL1129267` (PMID:8759640)
- `CHEMBL376` Rattus norvegicus (Rattus norvegicus): `Decrease = 59.0 %` | pChEMBL=- | `CHEMBL1129267` (PMID:8759640)
- `CHEMBL376` Rattus norvegicus (Rattus norvegicus): `Decrease = 100.0 %` | pChEMBL=- | `CHEMBL1129267` (PMID:8759640)
- `CHEMBL614874` Monkey (Cercopithecidae): `ED50 = 0.43 mg.kg-1` | pChEMBL=- | `CHEMBL1129267` (PMID:8759640)
- `CHEMBL339` D(2) dopamine receptor (Rattus norvegicus): `Ki = 63.1 nM` | pChEMBL=7.20 | `CHEMBL1143544` (PMID:15808487)
- `CHEMBL219` D(4) dopamine receptor (Homo sapiens): `Ki = 371.54 nM` | pChEMBL=6.43 | `CHEMBL1143544` (PMID:15808487)

### Source ChEMBL Documents
- `CHEMBL1129267` (PMID:8759640, 1996 J Med Chem): Aryl 1-but-3-ynyl-4-phenyl-1,2,3,6-tetrahydropyridines as potential antipsychotic agents: synthesis and structure-activity relationships.
- `CHEMBL1143544` (PMID:15808487, 2005 Bioorg Med Chem Lett): The role of QSAR in dopamine interactions.