<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL120066 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Cmax Audit: `15pgdh_CHEMBL120066` (`CHEMBL120066`, target `15pgdh`)

**Verdict:** `PK_LOW_EXPOSURE`

### RDKit Physicochemical & Structural Alert Profile
- **MW**: 343.76 Da | **ALogP**: 5.59 | **TPSA**: 29.1 A^2
- **HBD / HBA / RotB**: 1 / 2 / 4 | **Ro5 violations**: 1
- **QED**: 0.6253 | **Fsp3**: 0.0 | **Rings (Aromatic)**: 3 (3)
- **PAINS**: None (0) | **BRENK**: None (0)
- **InChIKey**: `YBIALBXEHDTAME-UHFFFAOYSA-N`

### Human Clinical & Pharmacokinetic Evidence
- **Development Phase**: Preclinical / Catalog (`max_phase = null` in ChEMBL; PubChem CID `9798194`)
- **Human Trials / Regulatory**: 0 studies in ClinicalTrials.gov v2, 0 OpenFDA drug labels/events, 0 EuropePMC human PK articles
- **Human PK Parameters**: Cmax = N/A (0 human PK data); plasma protein binding fu = N/A; oral bioavailability %F = N/A; t1/2 = N/A

### ChEMBL & PubChem Bioactivity / ADMET
- **ChEMBL (`CHEMBL120066`, 2 records, `PMID:15177483`, *Bioorg Med Chem Lett* 2004)**:
  - Murine His-MAPK p38-alpha (`CHEMBL2336`): `IC50 = 11000.0 nM` (`11.0 uM`, `pChEMBL = 4.96`).
  - *Mus musculus* (`CHEMBL375`) LPS-induced TNF-alpha release upon oral administration: only **`6.0%` inhibition** (negligible oral in vivo efficacy).
- **PubChem (`CID 9798194`, `BDBM50148707`, 2 bioassays)**: mirrors `AID 127265` (`11 uM`) and `AID 115033`. Zero 15-PGDH, hERG, or human PK data.

### PK & Safety Rationale
Assigned **`PK_LOW_EXPOSURE`**: `CHEMBL120066` has 0 human trials, 0 human PK/Cmax/fu/%F measurements, 0 RDKit PAINS/BRENK alerts, and no potent (<1 uM) off-targets (`11 uM` mouse p38alpha). Crucially, it violates Lipinski lipophilicity (`ALogP 5.59`, `Ro5 = 1`, `TPSA 29.1 A^2`) and achieved only `6.0%` TNF-alpha inhibition upon oral dosing in mice (`PMID:15177483`), pointing to poor aqueous solubility, high plasma protein binding, and low free oral exposure.
