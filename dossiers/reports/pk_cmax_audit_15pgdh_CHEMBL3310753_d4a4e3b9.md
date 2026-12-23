<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL3310753 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Cmax Audit: 15pgdh_CHEMBL3310753 (CHEMBL3310753)

**Verdict:** `PK_LOW_EXPOSURE`

## 1. Identity & Clinical / Regulatory Status
- **ChEMBL:** `CHEMBL3310753` (`pref_name`: None, `max_phase`: None, `oral`: False)
- **PubChem:** CID 118706772 (InChIKey `WCGQJQRQKIKLGY-UHFFFAOYSA-N`, formula `C20H20N2O2`)
- **ClinicalTrials.gov v2:** 0 studies found
- **OpenFDA Drug Labels:** 0 records (HTTP 404)
- **EuropePMC (ID/InChIKey queries):** 0 / 0 hits
- **Human PK Parameters:** Cmax = none (0), fu = none (0), oral %F = none (0), t1/2 = none (0)

## 2. RDKit Physicochemical & Structural Alert Profile
- **MW:** 320.39 Da | **ALogP:** 3.49 | **TPSA:** 47.28 A2
- **HBD:** 1 | **HBA:** 3 | **RotB:** 4 | **Ro5 violations:** 0 | **QED:** 0.8003
- **Alerts:** PAINS: none (count=0); BRENK: none (count=0)

## 3. Verified ChEMBL Bioactivities (3 records)
- `CHEMBL2564` (Metabotropic glutamate receptor 5): EC50 = 1202.26 nM, pChEMBL=5.92 [CHEMBL3351812, PMID:24961642] — Positive allosteric modulation of rat mGlu5 receptor expressed in HEK293 cells
- `CHEMBL2564` (Metabotropic glutamate receptor 5): Activity = 49.0 % [CHEMBL3351812, PMID:24961642] — Positive allosteric modulation of rat mGlu5 receptor expressed in HEK293 cells relative to glutamate
- `CHEMBL2564` (Metabotropic glutamate receptor 5): EC50 = 1199.0 nM, pChEMBL=5.92 [CHEMBL3351812, PMID:24961642] — Positive allosteric modulation of rat mGlu5 receptor expressed in HEK293 cells

## 4. PK Reachability & Safety Assessment
Preclinical catalog dihydropyrazolo[1,5-a]pyridine alcohol with 0 human trials, 0 OpenFDA labels, and 0 human PK/Cmax/fu/%F data. ChEMBL records micromolar rat mGlu5 PAM activity (CHEMBL2564, EC50 = 1199.0 nM and 1202.26 nM, pChEMBL=5.92, 49.0% efficacy, CHEMBL3351812, PMID:24961642). RDKit shows Ro5=0, QED=0.8003, 0 PAINS, and 0 BRENK alerts; notably, PMID:24961642 reports problematic oxidative metabolism and high in vivo clearance across this chemical series, supporting PK_LOW_EXPOSURE.
