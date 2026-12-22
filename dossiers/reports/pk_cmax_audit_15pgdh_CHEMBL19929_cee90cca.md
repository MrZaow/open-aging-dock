<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL19929 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Cmax Audit: `15pgdh_CHEMBL19929` (`CHEMBL19929`, target `15pgdh`)

**Verdict:** `PK_SAFETY_BLOCK`

### RDKit Physicochemical & Structural Alert Profile
- **MW**: 391.49 Da | **ALogP**: 4.49 | **TPSA**: 52.15 A^2
- **HBD / HBA / RotB**: 2 / 3 / 3 | **Ro5 violations**: 0
- **QED**: 0.6469 | **Fsp3**: 0.375 | **Rings (Aromatic)**: 4 (3)
- **PAINS**: None (0) | **BRENK**: triple_bond
- **InChIKey**: `RSOAZPUSESOBKJ-UHFFFAOYSA-N`

### Human Clinical & Pharmacokinetic Evidence
- **Development Phase**: Preclinical / Catalog (`max_phase = null` in ChEMBL; PubChem CID `44272910`)
- **Human Trials / Regulatory**: 0 studies in ClinicalTrials.gov v2, 0 OpenFDA drug labels/events, 0 EuropePMC human PK articles
- **Human PK Parameters**: Cmax = N/A (0 human PK data); plasma protein binding fu = N/A; oral bioavailability %F = N/A; t1/2 = N/A

### ChEMBL & PubChem Bioactivity / ADMET
- **ChEMBL (`CHEMBL19929`, 3 records, `PMID:14980668`, *Bioorg Med Chem Lett* 2004)**:
  - Rat brain NMDA receptor `Grin1/Grin2b` (`CHEMBL2096666`, `[3H]ifenprodil` displacement): `IC50 > 1000.0 nM` (`>1.0 uM`).
  - *Rattus norvegicus* (`CHEMBL376`) 6-OHDA anti-Parkinsonian p.o. model: `MED = Not active`.
  - *Rattus norvegicus* (`CHEMBL376`) formalin neuropathic pain p.o. model: `MED = Not active`.
- **PubChem (`CID 44272910`, `BDBM50140338`, 5 bioassays)**: mirrors the 3 ChEMBL records (`AID 146078`, `AID 185040`, `AID 185042`) plus `AID 493017` (Wombat BeliefDocking). Zero 15-PGDH, hERG, CYP, or human PK measurements.

### PK & Safety Rationale
Assigned **`PK_SAFETY_BLOCK`**: the molecule carries an RDKit BRENK reactive/toxic alert (`triple_bond` on the aryl-alkyne linker) coupled with a lipophilic basic 4-(4-fluorobenzyl)piperidine moiety (`ALogP 4.49`, `TPSA 52.15`, `MW 391.49`), a classic hERG/ion-channel risk motif. Moreover, oral administration in two *Rattus norvegicus* models (`PMID:14980668`) showed `Not active`, indicating inadequate oral CNS/systemic exposure or potency, while human Cmax/fu/%F and >1 uM NMDA NR2B selectivity remain uncharacterized.
