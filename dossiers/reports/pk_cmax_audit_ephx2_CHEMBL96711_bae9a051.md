<!-- task_key=pk_cmax_audit:ephx2_CHEMBL96711 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Cmax Audit: `ephx2_CHEMBL96711` (`CHEMBL96711`, target `ephx2`)

**Verdict:** `PK_SAFETY_BLOCK`

### RDKit Physicochemical & Structural Alert Profile
- **MW**: 345.36 Da | **ALogP**: 3.31 | **TPSA**: 96.03 A^2
- **HBD / HBA / RotB**: 1 / 4 / 2 | **Ro5 violations**: 0
- **QED**: 0.667 | **Fsp3**: 0.2 | **Rings (Aromatic)**: 4 (2)
- **PAINS**: None (0) | **BRENK**: nitro_group, Oxygen-nitrogen_single_bond
- **InChIKey**: `XKSNMCMXEVQOCT-UHFFFAOYSA-N`

### Human Clinical & Pharmacokinetic Evidence
- **Development Phase**: Preclinical / Catalog (`max_phase = null` in ChEMBL; PubChem CID `44327208`)
- **Human Trials / Regulatory**: 0 studies in ClinicalTrials.gov v2, 0 OpenFDA drug labels/events, 0 EuropePMC human PK articles
- **Human PK Parameters**: Cmax = N/A (0 human PK data); plasma protein binding fu = N/A; oral bioavailability %F = N/A; t1/2 = N/A

### ChEMBL & PubChem Bioactivity / ADMET
- **ChEMBL (`CHEMBL96711`, 8 records, doc `CHEMBL1128083`, *Bioorg Med Chem Lett* 1995, no PMID)**:
  - Rabbit chondrocyte neutral metalloprotease (`CHEMBL612545`): `36.0%` inhibition at `1 uM`, `20.0%` at `10 uM`, `-7.0%` at `0.1 uM`.
  - Rat spleen lymphocyte ConA proliferation (`CHEMBL376`): `22.0%` inhibition at `10 uM`, `15.0%` at `1 uM`, `6-9%` at `0.001-0.1 uM`.
- **PubChem (`CID 44327208`, 8 bioassays)**: mirrors the 8 ChEMBL assays (`AID 147518-147525`, `AID 196278-196410`, all Unspecified). Zero sEH (`ephx2`), hERG, Ames, or human PK data.

### PK & Safety Rationale
Assigned **`PK_SAFETY_BLOCK`**: `CHEMBL96711` carries a classic mutagenic/hepatotoxic aromatic nitro group, triggering two RDKit BRENK structural alerts (`nitro_group`, `Oxygen-nitrogen_single_bond`). While Ro5-compliant (`MW 345.36`, `ALogP 3.31`, `TPSA 96.03`, `QED 0.667`), aromatic nitro reduction to nitroso/hydroxylamine intermediates poses severe genotoxicity and hepatotoxicity risks, alongside 0 human PK/Cmax/fu/%F data.
