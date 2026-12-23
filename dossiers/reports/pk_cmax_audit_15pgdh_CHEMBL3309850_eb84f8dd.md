<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL3309850 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Cmax Audit: 15pgdh_CHEMBL3309850 (CHEMBL3309850)

**Verdict:** `PK_SAFETY_BLOCK`

## 1. Identity & Clinical / Regulatory Status
- **ChEMBL:** `CHEMBL3309850` (`pref_name`: None, `max_phase`: None, `oral`: False)
- **PubChem:** CID 118706138 (InChIKey `NZUUDMOPBXMRKX-UHFFFAOYSA-N`, formula `C21H20N2O2`)
- **ClinicalTrials.gov v2:** 0 studies found
- **OpenFDA Drug Labels:** 0 records (HTTP 404)
- **EuropePMC (ID/InChIKey queries):** 0 / 0 hits
- **Human PK Parameters:** Cmax = none (0), fu = none (0), oral %F = none (0), t1/2 = none (0)

## 2. RDKit Physicochemical & Structural Alert Profile
- **MW:** 332.4 Da | **ALogP:** 3.91 | **TPSA:** 44.12 A2
- **HBD:** 0 | **HBA:** 3 | **RotB:** 5 | **Ro5 violations:** 0 | **QED:** 0.7114
- **Alerts:** PAINS: none (count=0); BRENK: none (count=0)

## 3. Verified ChEMBL Bioactivities (3 records)
- `CHEMBL2564` (Metabotropic glutamate receptor 5): EC50 = 123.03 nM, pChEMBL=6.91 [CHEMBL3351812, PMID:24961642] — Positive allosteric modulation of rat mGlu5 receptor expressed in HEK293 cells
- `CHEMBL2564` (Metabotropic glutamate receptor 5): Activity = 73.0 % [CHEMBL3351812, PMID:24961642] — Positive allosteric modulation of rat mGlu5 receptor expressed in HEK293 cells relative to glutamate
- `CHEMBL2564` (Metabotropic glutamate receptor 5): EC50 = 124.0 nM, pChEMBL=6.91 [CHEMBL3351812, PMID:24961642] — Positive allosteric modulation of rat mGlu5 receptor expressed in HEK293 cells

## 4. PK Reachability & Safety Assessment
Preclinical catalog dihydropyrazolo[1,5-a]pyridin-4(5H)-one with 0 human trials, 0 OpenFDA labels, and 0 human PK/Cmax/fu/%F. ChEMBL documents potent nanomolar CNS off-target activity as a rat mGlu5 positive allosteric modulator (CHEMBL2564, EC50 = 123.03 nM and 124.0 nM, pChEMBL=6.91, 73.0% efficacy, CHEMBL3351812, PMID:24961642). Combined with BBB-permeant TPSA (44.12 A2) and PMID:24961642 reporting problematic oxidative metabolism and in vivo clearance for this series, potent CNS mGlu5 modulation blocks progression (PK_SAFETY_BLOCK).
