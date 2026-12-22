<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL19945 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Cmax Audit: `15pgdh_CHEMBL19945` (`CHEMBL19945`, target `15pgdh`)

**Verdict:** `PK_SAFETY_BLOCK`

### RDKit Physicochemical & Structural Alert Profile
- **MW**: 377.46 Da | **ALogP**: 4.1 | **TPSA**: 52.15 A^2
- **HBD / HBA / RotB**: 2 / 3 / 4 | **Ro5 violations**: 0
- **QED**: 0.6732 | **Fsp3**: 0.348 | **Rings (Aromatic)**: 4 (3)
- **PAINS**: None (0) | **BRENK**: triple_bond
- **InChIKey**: `CELVXYVYDLKIDH-UHFFFAOYSA-N`

### Human Clinical & Pharmacokinetic Evidence
- **Development Phase**: Preclinical / Catalog (`max_phase = null` in ChEMBL; PubChem CID `44272944`)
- **Human Trials / Regulatory**: 0 studies in ClinicalTrials.gov v2, 0 OpenFDA drug labels/events, 0 EuropePMC human PK articles
- **Human PK Parameters**: Cmax = N/A (0 human PK data); plasma protein binding fu = N/A; oral bioavailability %F = N/A; t1/2 = N/A

### ChEMBL & PubChem Bioactivity / ADMET
- **ChEMBL (`CHEMBL19945`, 3 records, `PMID:14980668`, *Bioorg Med Chem Lett* 2004)**:
  - Rat brain NMDA receptor `Grin1/Grin2b` (`CHEMBL2096666`, `[3H]ifenprodil` displacement): **`IC50 = 481.0 nM`** (`0.481 uM`, `pChEMBL = 6.32`).
  - *Rattus norvegicus* (`CHEMBL376`) 6-OHDA anti-Parkinsonian p.o. model: `MED = Not active`.
  - *Rattus norvegicus* (`CHEMBL376`) formalin neuropathic pain p.o. model: `MED = Not active`.
- **PubChem (`CID 44272944`, `BDBM50140329`, 5 bioassays)**: mirrors ChEMBL NR2B active hit (`AID 146078`, `0.481 uM`), rat p.o. assays (`AID 185040`, `AID 185042`), and `AID 493017`. Zero 15-PGDH, hERG, or human PK data.

### PK & Safety Rationale
Assigned **`PK_SAFETY_BLOCK`**: `CHEMBL19945` has a confirmed sub-micromolar CNS off-target (`IC50 = 481.0 nM` at rat NMDA NR1A/2B, `CHEMBL2096666`), triggers an RDKit BRENK structural alert (`triple_bond` in a propargylamine `C#CCN` bioactivation motif), and contains a basic 4-(4-fluorophenethyl)piperidine (`ALogP 4.1`, `TPSA 52.15`) posing hERG channel risk. Despite `Not active` p.o. readouts in rat CNS models (`PMID:14980668`), the NR2B off-target and reactive propargylamine alert preclude chronic systemic dosing.
