<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL109171 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Cmax Safety Audit: `15pgdh_CHEMBL109171` (`CHEMBL109171`)

**Target:** `15pgdh` | **Verdict:** `PK_SAFETY_BLOCK` | **Class:** 4-Phenyl-1,2,3,6-tetrahydropyridine (MPTP-scaffold) butynyl-phenol D2 ligand

### Executive Rationale
Nanomolar D(2) dopamine receptor off-target affinity (rat D2 Ki = 53.7-54.0 nM, pChEMBL 7.27; PMID:8759640, PMID:15808487), in vivo mouse locomotor suppression (ED50 = 1.5 mg/kg i.p.), MPTP-like 4-phenyl-1,2,3,6-tetrahydropyridine neurotoxicophore scaffold, and RDKit Brenk alert `triple_bond`.
No human clinical trials, FDA drug labels/adverse events, or human PK parameters (`Cmax`, `fu`, `%F`, `t1/2`, `Vd`, `CL`) exist for `CHEMBL109171`.

### Human PK & Regulatory Coverage (Live HTTP Queries)
- **ChEMBL (`CHEMBL109171`):** `pref_name=None`, `max_phase=None`, `oral=False`, `first_approval=None`, mechanisms=0, indications=0
- **PubChem PUG-REST (InChIKey `JLZXBPBMBUIBQC-UHFFFAOYSA-N`):** CID(s) `10614402`
- **ClinicalTrials.gov v2:** 0 studies matching `CHEMBL109171` (0 human trials)
- **EuropePMC:** 0 direct hits for `"CHEMBL109171"` (0 human PK / Cmax studies)
- **OpenFDA (`label` / `event`):** 0 labels / 0 FAERS events
- **Human PK Parameters (`Cmax`, `fu`, `%F`):** 0 human values available (preclinical compound).

### RDKit Physicochemical & Structural Alert Profile
- **Canonical SMILES:** `Oc1ccc(C#CCCN2CC=C(c3ccccc3)CC2)cc1`
- **MW:** 303.41 Da | **ALogP:** 3.92 | **TPSA:** 23.47 A^2
- **HBD / HBA:** 1 / 2 | **RotB:** 3 | **Rings (Arom):** 3 (2) | **Fsp3:** 0.238
- **Lipinski Ro5 violations:** 0 | **QED:** 0.8687
- **PAINS alerts:** None | **Brenk alerts:** triple_bond | **MPTP-like scaffold:** YES (4-aryl-1,2,3,6-tetrahydropyridine match)

### Verified ChEMBL Bioactivities (4 records)
- `CHEMBL339` D(2) dopamine receptor (Rattus norvegicus): `Ki = 54.0 nM` | pChEMBL=7.27 | `CHEMBL1129267` (PMID:8759640)
- `CHEMBL375` Mus musculus (Mus musculus): `ED50 = 1.5 mg.kg-1` | pChEMBL=- | `CHEMBL1129267` (PMID:8759640)
- `CHEMBL376` Rattus norvegicus (Rattus norvegicus): `ED50 > 30.0 mg.kg-1` | pChEMBL=- | `CHEMBL1129267` (PMID:8759640)
- `CHEMBL339` D(2) dopamine receptor (Rattus norvegicus): `Ki = 53.7 nM` | pChEMBL=7.27 | `CHEMBL1143544` (PMID:15808487)

### Source ChEMBL Documents
- `CHEMBL1129267` (PMID:8759640, 1996 J Med Chem): Aryl 1-but-3-ynyl-4-phenyl-1,2,3,6-tetrahydropyridines as potential antipsychotic agents: synthesis and structure-activity relationships.
- `CHEMBL1143544` (PMID:15808487, 2005 Bioorg Med Chem Lett): The role of QSAR in dopamine interactions.