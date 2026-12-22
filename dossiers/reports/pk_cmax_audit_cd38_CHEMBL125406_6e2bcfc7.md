<!-- task_key=pk_cmax_audit:cd38_CHEMBL125406 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Cmax Audit: `cd38_CHEMBL125406` (`CHEMBL125406`, target `cd38`)

**Verdict:** `PK_LOW_EXPOSURE`

### RDKit Physicochemical & Structural Alert Profile
- **MW**: 375.49 Da | **ALogP**: 4.59 | **TPSA**: 37.38 A^2
- **HBD / HBA / RotB**: 0 / 2 / 2 | **Ro5 violations**: 0
- **QED**: 0.6569 | **Fsp3**: 0.217 | **Rings (Aromatic)**: 5 (3)
- **PAINS**: None (0) | **BRENK**: None (0)
- **InChIKey**: `UATSKMRSHVFSOE-UHFFFAOYSA-N`

### Human Clinical & Pharmacokinetic Evidence
- **Development Phase**: Preclinical / Catalog (`max_phase = null` in ChEMBL; PubChem CID `10407141`)
- **Human Trials / Regulatory**: 0 studies in ClinicalTrials.gov v2, 0 OpenFDA drug labels/events, 0 EuropePMC human PK articles
- **Human PK Parameters**: Cmax = N/A (0 human PK data); plasma protein binding fu = N/A; oral bioavailability %F = N/A; t1/2 = N/A

### ChEMBL & PubChem Bioactivity / ADMET
- **ChEMBL (`CHEMBL125406`, 1 record, `PMID:1331449`, *J Med Chem* 1992)**:
  - Rat uterine Oxytocin receptor (`CHEMBL3996`, `[3H]oxytocin` binding): `IC50 = 3000.0 nM` (`3.0 uM`, `pChEMBL = 5.52`).
- **PubChem (`CID 10407141`, `BDBM50001432`, 1 bioassay)**: `AID 151813` (`3 uM`, Active at oxytocin receptor). Zero CD38, hERG, CYP, or microsomal stability data.

### PK & Safety Rationale
Assigned **`PK_LOW_EXPOSURE`**: `CHEMBL125406` has 0 human clinical trials, 0 human PK/Cmax/fu/%F measurements, 0 PAINS alerts, and 0 BRENK alerts. Its only measured bioactivity is weak-to-moderate micromolar antagonism at rat oxytocin receptor (`IC50 = 3000.0 nM`, `PMID:1331449`; note the paper reports spiroindenepiperidines as orally bioavailable in animals, e.g., L-366,509, but no PK parameters are available for `CHEMBL125406` itself). With high lipophilicity (`ALogP 4.59`), low polarity (`TPSA 37.38`), and unverified CD38 target engagement or free plasma exposure, reachable human Cmax is unestablished.
