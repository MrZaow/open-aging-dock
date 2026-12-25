<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL106742 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Cmax Safety Audit: `15pgdh_CHEMBL106742` (`CHEMBL106742`)

**Target:** `15pgdh` | **Verdict:** `PK_SAFETY_BLOCK` | **Class:** Indoline-piperidine D4/D2/alpha-1 antagonist

### Executive Rationale
Potent human D(4) dopamine receptor off-target affinity (Ki = 4.0 nM, pChEMBL 8.40; PMID:12372512) with CNS-penetrant lipophilic profile (MW 376.54, TPSA 23.55 A^2, ALogP 4.88).
No human clinical trials, FDA drug labels/adverse events, or human PK parameters (`Cmax`, `fu`, `%F`, `t1/2`, `Vd`, `CL`) exist for `CHEMBL106742`.

### Human PK & Regulatory Coverage (Live HTTP Queries)
- **ChEMBL (`CHEMBL106742`):** `pref_name=None`, `max_phase=None`, `oral=False`, `first_approval=None`, mechanisms=0, indications=0
- **PubChem PUG-REST (InChIKey `IJOCAJHKCOKPFB-UHFFFAOYSA-N`):** CID(s) `44336050`
- **ClinicalTrials.gov v2:** 0 studies matching `CHEMBL106742` (0 human trials)
- **EuropePMC:** 0 direct hits for `"CHEMBL106742"` (0 human PK / Cmax studies)
- **OpenFDA (`label` / `event`):** 0 labels / 0 FAERS events
- **Human PK Parameters (`Cmax`, `fu`, `%F`):** 0 human values available (preclinical compound).

### RDKit Physicochemical & Structural Alert Profile
- **Canonical SMILES:** `Cc1ccc(CN2CCC(CC(=O)N3c4ccccc4CC3C)CC2)cc1C`
- **MW:** 376.54 Da | **ALogP:** 4.88 | **TPSA:** 23.55 A^2
- **HBD / HBA:** 0 / 2 | **RotB:** 4 | **Rings (Arom):** 4 (2) | **Fsp3:** 0.48
- **Lipinski Ro5 violations:** 0 | **QED:** 0.7589
- **PAINS alerts:** None | **Brenk alerts:** None | **MPTP-like scaffold:** No

### Verified ChEMBL Bioactivities (3 records)
- `CHEMBL217` D(2) dopamine receptor (Homo sapiens): `Ki = 306.0 nM` | pChEMBL=6.51 | `CHEMBL1134936` (PMID:12372512)
- `CHEMBL219` D(4) dopamine receptor (Homo sapiens): `Ki = 4.0 nM` | pChEMBL=8.40 | `CHEMBL1134936` (PMID:12372512)
- `CHEMBL1907610` Adrenergic receptor alpha-1 (Rattus norvegicus): `Ki = 118.0 nM` | pChEMBL=6.93 | `CHEMBL1134936` (PMID:12372512)

### Source ChEMBL Documents
- `CHEMBL1134936` (PMID:12372512, 2002 Bioorg Med Chem Lett): Indoline and piperazine containing derivatives as a novel class of mixed D(2)/D(4) receptor antagonists. Part 1: identification and structure-activity relationships.