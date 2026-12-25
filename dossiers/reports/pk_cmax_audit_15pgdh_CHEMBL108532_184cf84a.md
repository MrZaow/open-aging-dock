<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL108532 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Cmax Safety Audit: `15pgdh_CHEMBL108532` (`CHEMBL108532`)

**Target:** `15pgdh` | **Verdict:** `PK_SAFETY_BLOCK` | **Class:** 4-Phenyl-1,2,3,6-tetrahydropyridine (MPTP-scaffold) butynyl-aniline dopaminergic ligand

### Executive Rationale
Sub-nanomolar human D(3) receptor affinity (Ki = 0.36 nM, pChEMBL 9.44), human D(2) mitogenesis EC50 = 9.8 nM (rat D2 Ki = 18.0-87.1 nM), in vivo CNS locomotor suppression (mouse ED50 = 0.68 mg/kg i.p., rat ED50 = 5.6 mg/kg p.o., 98% decrease in rat substantia nigra DA neuron firing at 2.5 mg/kg i.p.; PMID:8759640, PMID:15808487), MPTP-like 4-phenyl-1,2,3,6-tetrahydropyridine scaffold, and RDKit Brenk alerts `aniline` + `triple_bond`.
No human clinical trials, FDA drug labels/adverse events, or human PK parameters (`Cmax`, `fu`, `%F`, `t1/2`, `Vd`, `CL`) exist for `CHEMBL108532`.

### Human PK & Regulatory Coverage (Live HTTP Queries)
- **ChEMBL (`CHEMBL108532`):** `pref_name=None`, `max_phase=None`, `oral=False`, `first_approval=None`, mechanisms=0, indications=0
- **PubChem PUG-REST (InChIKey `KHTVRVDYYAMNRK-UHFFFAOYSA-N`):** CID(s) `10780717`
- **ClinicalTrials.gov v2:** 0 studies matching `CHEMBL108532` (0 human trials)
- **EuropePMC:** 0 direct hits for `"CHEMBL108532"` (0 human PK / Cmax studies)
- **OpenFDA (`label` / `event`):** 0 labels / 0 FAERS events
- **Human PK Parameters (`Cmax`, `fu`, `%F`):** 0 human values available (preclinical compound).

### RDKit Physicochemical & Structural Alert Profile
- **Canonical SMILES:** `Nc1cccc(C#CCCN2CC=C(c3ccccc3)CC2)c1`
- **MW:** 302.42 Da | **ALogP:** 3.8 | **TPSA:** 29.26 A^2
- **HBD / HBA:** 1 / 2 | **RotB:** 3 | **Rings (Arom):** 3 (2) | **Fsp3:** 0.238
- **Lipinski Ro5 violations:** 0 | **QED:** 0.69
- **PAINS alerts:** None | **Brenk alerts:** aniline, triple_bond | **MPTP-like scaffold:** YES (4-aryl-1,2,3,6-tetrahydropyridine match)

### Verified ChEMBL Bioactivities (13 records)
- `CHEMBL339` D(2) dopamine receptor (Rattus norvegicus): `Ki = 87.0 nM` | pChEMBL=7.06 | `CHEMBL1129267` (PMID:8759640)
- `CHEMBL375` Mus musculus (Mus musculus): `ED50 = 0.68 mg.kg-1` | pChEMBL=- | `CHEMBL1129267` (PMID:8759640)
- `CHEMBL376` Rattus norvegicus (Rattus norvegicus): `ED50 = 5.6 mg.kg-1` | pChEMBL=- | `CHEMBL1129267` (PMID:8759640)
- `CHEMBL339` D(2) dopamine receptor (Rattus norvegicus): `Ki = 18.0 nM` | pChEMBL=7.75 | `CHEMBL1129267` (PMID:8759640)
- `CHEMBL234` D(3) dopamine receptor (Homo sapiens): `Ki = 0.36 nM` | pChEMBL=9.44 | `CHEMBL1129267` (PMID:8759640)
- `CHEMBL273` 5-hydroxytryptamine receptor 1A (Rattus norvegicus): `Ki = 1547.0 nM` | pChEMBL=5.81 | `CHEMBL1129267` (PMID:8759640)
- `CHEMBL1907610` Adrenergic receptor alpha-1 (Rattus norvegicus): `Ki = 107.0 nM` | pChEMBL=6.97 | `CHEMBL1129267` (PMID:8759640)
- `CHEMBL217` D(2) dopamine receptor (Homo sapiens): `Max effect = 75.0 %` | pChEMBL=- | `CHEMBL1129267` (PMID:8759640)
- `CHEMBL217` D(2) dopamine receptor (Homo sapiens): `EC50 = 9.8 nM` | pChEMBL=8.01 | `CHEMBL1129267` (PMID:8759640)
- `CHEMBL376` Rattus norvegicus (Rattus norvegicus): `Decrease = 42.0 %` | pChEMBL=- | `CHEMBL1129267` (PMID:8759640)
- `CHEMBL376` Rattus norvegicus (Rattus norvegicus): `Decrease = 98.0 %` | pChEMBL=- | `CHEMBL1129267` (PMID:8759640)
- `CHEMBL614874` Monkey (Cercopithecidae): `ED50 = 9.3 mg.kg-1` | pChEMBL=- | `CHEMBL1129267` (PMID:8759640)
- `CHEMBL339` D(2) dopamine receptor (Rattus norvegicus): `Ki = 87.1 nM` | pChEMBL=7.06 | `CHEMBL1143544` (PMID:15808487)

### Source ChEMBL Documents
- `CHEMBL1129267` (PMID:8759640, 1996 J Med Chem): Aryl 1-but-3-ynyl-4-phenyl-1,2,3,6-tetrahydropyridines as potential antipsychotic agents: synthesis and structure-activity relationships.
- `CHEMBL1143544` (PMID:15808487, 2005 Bioorg Med Chem Lett): The role of QSAR in dopamine interactions.