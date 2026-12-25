<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL109548 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Cmax Safety Audit: `15pgdh_CHEMBL109548` (`CHEMBL109548`)

**Target:** `15pgdh` | **Verdict:** `PK_SAFETY_BLOCK` | **Class:** 4-Fluorobenzoylpiperidine-indanone 5-HT2A antagonist

### Executive Rationale
Potent serotonin 5-HT2A receptor off-target affinity (rat aorta Kd = 7.413 nM, pChEMBL 8.13; rat frontal cortex Ki = 26.3 nM, pChEMBL 7.58; PMID:11754579, PMID:10966742) with 30-42-fold selectivity over 5-HT2B (Kd = 218.78 nM) and 5-HT2C (Ki = 1096.48 nM) and CNS-penetrant physicochemical properties (TPSA 37.38 A^2, ALogP 4.09).
No human clinical trials, FDA drug labels/adverse events, or human PK parameters (`Cmax`, `fu`, `%F`, `t1/2`, `Vd`, `CL`) exist for `CHEMBL109548`.

### Human PK & Regulatory Coverage (Live HTTP Queries)
- **ChEMBL (`CHEMBL109548`):** `pref_name=None`, `max_phase=None`, `oral=False`, `first_approval=None`, mechanisms=0, indications=0
- **PubChem PUG-REST (InChIKey `GMDLSAWBJALPNC-UHFFFAOYSA-N`):** CID(s) `44326982`
- **ClinicalTrials.gov v2:** 0 studies matching `CHEMBL109548` (0 human trials)
- **EuropePMC:** 0 direct hits for `"CHEMBL109548"` (0 human PK / Cmax studies)
- **OpenFDA (`label` / `event`):** 0 labels / 0 FAERS events
- **Human PK Parameters (`Cmax`, `fu`, `%F`):** 0 human values available (preclinical compound).

### RDKit Physicochemical & Structural Alert Profile
- **Canonical SMILES:** `O=C1CC(CN2CCC(C(=O)c3ccc(F)cc3)CC2)c2ccccc21`
- **MW:** 351.42 Da | **ALogP:** 4.09 | **TPSA:** 37.38 A^2
- **HBD / HBA:** 0 / 3 | **RotB:** 4 | **Rings (Arom):** 4 (2) | **Fsp3:** 0.364
- **Lipinski Ro5 violations:** 0 | **QED:** 0.7788
- **PAINS alerts:** None | **Brenk alerts:** None | **MPTP-like scaffold:** No

### Verified ChEMBL Bioactivities (7 records)
- `CHEMBL322` 5-hydroxytryptamine receptor 2A (Rattus norvegicus): `Ki = 26.3 nM` | pChEMBL=7.58 | `CHEMBL1135402` (PMID:11754579)
- `CHEMBL322` 5-hydroxytryptamine receptor 2A (Rattus norvegicus): `Kd = 7.413 nM` | pChEMBL=8.13 | `CHEMBL1135402` (PMID:11754579)
- `CHEMBL323` 5-hydroxytryptamine receptor 2B (Rattus norvegicus): `Kd = 218.78 nM` | pChEMBL=6.66 | `CHEMBL1135402` (PMID:11754579)
- `CHEMBL225` 5-hydroxytryptamine receptor 2C (Homo sapiens): `Ki = 1096.48 nM` | pChEMBL=5.96 | `CHEMBL1135402` (PMID:11754579)
- `CHEMBL2111398` Serotonin receptor 2a and 2b (5HT2A and 5HT2B) (Rattus norvegicus): `Ratio = 30.0` | pChEMBL=- | `CHEMBL1135402` (PMID:11754579)
- `CHEMBL2111383` Serotonin receptor 2a and 2c (5HT2A and 5HT2C) (Rattus norvegicus): `Ratio = 42.0` | pChEMBL=- | `CHEMBL1135402` (PMID:11754579)
- `CHEMBL322` 5-hydroxytryptamine receptor 2A (Rattus norvegicus): `Ki = 26.3 nM` | pChEMBL=7.58 | `CHEMBL1133626` (PMID:10966742)

### Source ChEMBL Documents
- `CHEMBL1133626` (PMID:10966742, 2000 J Med Chem): GRid-INdependent descriptors (GRIND): a novel class of alignment-independent three-dimensional molecular descriptors.
- `CHEMBL1135402` (PMID:11754579, 2002 J Med Chem): New serotonin 5-HT(2A), 5-HT(2B), and 5-HT(2C) receptor antagonists: synthesis, pharmacology, 3D-QSAR, and molecular modeling of (aminoalkyl)benzo and heterocycloalkanones.