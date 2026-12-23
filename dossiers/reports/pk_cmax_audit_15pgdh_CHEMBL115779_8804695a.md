<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL115779 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Cmax Audit: 15pgdh_CHEMBL115779 (CHEMBL115779)

**Verdict:** `PK_LOW_EXPOSURE`

## 1. Identity & Clinical / Regulatory Status
- **ChEMBL:** `CHEMBL115779` (`pref_name`: None, `max_phase`: None, `oral`: False)
- **PubChem:** CID 10786035 (InChIKey `VKKSPOMAAWSDMV-UHFFFAOYSA-N`, formula `C23H28N2O3`)
- **ClinicalTrials.gov v2:** 0 studies found
- **OpenFDA Drug Labels:** 0 records (HTTP 404)
- **EuropePMC (ID/InChIKey queries):** 0 / 0 hits
- **Human PK Parameters:** Cmax = none (0), fu = none (0), oral %F = none (0), t1/2 = none (0)

## 2. RDKit Physicochemical & Structural Alert Profile
- **MW:** 380.49 Da | **ALogP:** 4.65 | **TPSA:** 78.43 A2
- **HBD:** 3 | **HBA:** 3 | **RotB:** 6 | **Ro5 violations:** 0 | **QED:** 0.6823
- **Alerts:** PAINS: none (count=0); BRENK: none (count=0)

## 3. Verified ChEMBL Bioactivities (2 records)
- `CHEMBL395` (HepG2): Activity = 75.0 % [CHEMBL1129612, PMID:8765518] — Compound was tested in vitro for up-regulation of low density lipoprotein (LDL) receptor in human hepatocytes (HepG2 cells) at a concentr...
- `CHEMBL3311` (Low-density lipoprotein receptor): EC50 = 2000.0 nM, pChEMBL=5.70 [CHEMBL1129612, PMID:8765518] — Concentration at which one-half of the maximum Low density lipoprotein receptor is upregulated in HepG2 cells

## 4. PK Reachability & Safety Assessment
Preclinical catalog benzamide with 0 human trials, 0 OpenFDA labels, and 0 human PK/Cmax/fu/%F data. ChEMBL lists 2 records from CHEMBL1129612 (PMID:8765518): upregulation of low-density lipoprotein receptor in HepG2 cells (CHEMBL3311 EC50 = 2000.0 nM, pChEMBL=5.70; CHEMBL395 Activity = 75.0%). RDKit indicates Ro5=0, QED=0.6823, 0 PAINS, and 0 BRENK alerts, with no cytotoxicity or hERG data and no human PK.
