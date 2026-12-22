<!-- task_key=pk_cmax_audit:hsd11b1_CHEMBL112039 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Cmax Audit: `hsd11b1_CHEMBL112039` (`CHEMBL112039`, target `hsd11b1`)

**Verdict:** `PK_LOW_EXPOSURE`

### RDKit Physicochemical & Structural Alert Profile
- **MW**: 366.55 Da | **ALogP**: 5.25 | **TPSA**: 41.79 A^2
- **HBD / HBA / RotB**: 0 / 3 / 2 | **Ro5 violations**: 1
- **QED**: 0.6577 | **Fsp3**: 0.792 | **Rings (Aromatic)**: 5 (0)
- **PAINS**: None (0) | **BRENK**: None (0)
- **InChIKey**: `RMALHIYLKVZMFX-RXPYYBBQSA-N`

### Human Clinical & Pharmacokinetic Evidence
- **Development Phase**: Preclinical / Catalog (`max_phase = null` in ChEMBL; PubChem CID `44340434`)
- **Human Trials / Regulatory**: 0 studies in ClinicalTrials.gov v2, 0 OpenFDA drug labels/events, 0 EuropePMC human PK articles
- **Human PK Parameters**: Cmax = N/A (0 human PK data); plasma protein binding fu = N/A; oral bioavailability %F = N/A; t1/2 = N/A

### ChEMBL & PubChem Bioactivity / ADMET
- **ChEMBL (`CHEMBL112039`, 1 record, `PMID:9379450`, *J Med Chem* 1997)**:
  - Human testicular microsomal CYP17A1 (`CHEMBL3522`, steroid 17-alpha-hydroxylase/17,20-lyase): `IC50 > 30000.0 nM` (`>30 uM`, inactive/spared).
- **PubChem (`CID 44340434`, `BDBM50061175`, 1 bioassay)**: mirrors `AID 53236` (`30 uM`, Unspecified). Zero HSD11B1, steroid-receptor, hERG, or human PK measurements.

### PK & Safety Rationale
Assigned **`PK_LOW_EXPOSURE`**: `CHEMBL112039` has 0 human trials, 0 human PK/Cmax/fu/%F data, 0 RDKit PAINS/BRENK alerts, and no measured potent off-targets (`CYP17A1 IC50 > 30000 nM`, `PMID:9379450`). However, its delta4-3-keto-androstene scaffold violates Lipinski lipophilicity (`ALogP 5.25`, `Ro5 = 1`, `TPSA 41.79`), predicting poor aqueous solubility, high plasma protein binding (low free fraction `fu`), and potential first-pass steroid metabolism, while theoretical endocrine/steroid-receptor cross-reactivity remains untested.
