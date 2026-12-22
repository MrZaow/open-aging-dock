<!-- task_key=pk_cmax_audit:cd38_CHEMBL117309 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Cmax Audit: `cd38_CHEMBL117309` (`CHEMBL117309`, target `cd38`)

**Verdict:** `PK_SAFETY_BLOCK`

### RDKit Physicochemical & Structural Alert Profile
- **MW**: 356.33 Da | **ALogP**: 3.13 | **TPSA**: 86.88 A^2
- **HBD / HBA / RotB**: 3 / 4 / 2 | **Ro5 violations**: 0
- **QED**: 0.6159 | **Fsp3**: 0.167 | **Rings (Aromatic)**: 4 (3)
- **PAINS**: None (0) | **BRENK**: phthalimide
- **InChIKey**: `ODHWLOJXFMYAOQ-UHFFFAOYSA-N`

### Human Clinical & Pharmacokinetic Evidence
- **Development Phase**: Preclinical / Catalog (`max_phase = null` in ChEMBL; PubChem CID `10948261`)
- **Human Trials / Regulatory**: 0 studies in ClinicalTrials.gov v2, 0 OpenFDA drug labels/events, 0 EuropePMC human PK articles
- **Human PK Parameters**: Cmax = N/A (0 human PK data); plasma protein binding fu = N/A; oral bioavailability %F = N/A; t1/2 = N/A

### ChEMBL & PubChem Bioactivity / ADMET
- **ChEMBL (`CHEMBL117309`, 1 record, `PMID:12139450`, *J Med Chem* 2002)**:
  - Recombinant human p56 Lck tyrosine kinase (`CHEMBL258`): `IC50 = 11000.0 nM` (`11.0 uM`, `pChEMBL = 4.96`, ATP-competitive inhibitor; parent lead `1` of an Lck/Hck kinase series).
- **PubChem (`CID 10948261`, `BDBM50116407`, 1 bioassay)**: mirrors `AID 223964` (`11 uM` Lck). Zero CD38, hERG, CYP, or human PK data.

### PK & Safety Rationale
Assigned **`PK_SAFETY_BLOCK`**: although Ro5-compliant (`MW 356.33`, `ALogP 3.13`, `TPSA 86.88`, `QED 0.6159`, `PAINS=0`), `CHEMBL117309` triggers an RDKit BRENK structural alert (`phthalimide` cyclic imide, an electrophilic/teratogenic-class pharmacophore) and acts as an ATP-competitive human tyrosine kinase inhibitor (`Lck IC50 = 11000.0 nM`, `PMID:12139450`, with known Hck homology) without kinome selectivity, hERG, or human PK data.
