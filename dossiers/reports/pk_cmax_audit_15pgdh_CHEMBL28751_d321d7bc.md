<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL28751 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Cmax Audit: 15pgdh_CHEMBL28751 (CHEMBL28751)

**Verdict:** `PK_LOW_EXPOSURE`

## 1. Identity & Clinical / Regulatory Status
- **ChEMBL:** `CHEMBL28751` (`pref_name`: None, `max_phase`: None, `oral`: False)
- **PubChem:** CID 10383833 (InChIKey `MJGWFNJRCIZVFM-UHFFFAOYSA-N`, formula `C17H17N3O4S`)
- **ClinicalTrials.gov v2:** 0 studies found
- **OpenFDA Drug Labels:** 0 records (HTTP 404)
- **EuropePMC (ID/InChIKey queries):** 0 / 0 hits
- **Human PK Parameters:** Cmax = none (0), fu = none (0), oral %F = none (0), t1/2 = none (0)

## 2. RDKit Physicochemical & Structural Alert Profile
- **MW:** 359.41 Da | **ALogP:** 3.2 | **TPSA:** 101.3 A2
- **HBD:** 2 | **HBA:** 5 | **RotB:** 4 | **Ro5 violations:** 0 | **QED:** 0.7447
- **Alerts:** PAINS: none (count=0); BRENK: none (count=0)

## 3. Verified ChEMBL Bioactivities (2 records)
- `CHEMBL4566` (Endothelin-1 receptor): IC50 = 42000.0 nM, pChEMBL=4.38 [CHEMBL1128243, PMID:7861414] — Inhibition of [125I]endothelin-l binding to endothelin A receptor of rat thoracic aorta smooth muscle cells
- `CHEMBL4566` (Endothelin-1 receptor): IC50 = 42000.0 nM, pChEMBL=4.38 [CHEMBL1128709, PMID:7731020] — Antagonism of [125 I]ET-1 binding to the rat endothelin receptor in vascular smooth muscle VSM-A10 cells.

## 4. PK Reachability & Safety Assessment
Preclinical catalog naphthalenesulfonamide with 0 human trials, 0 OpenFDA labels, and 0 human PK/Cmax/fu/%F data. ChEMBL records weak Endothelin-1 receptor (CHEMBL4566) IC50 = 42000.0 nM (pChEMBL=4.38) across CHEMBL1128243 (PMID:7861414) and CHEMBL1128709 (PMID:7731020). RDKit shows Ro5=0, QED=0.7447, TPSA=101.3 A2, 0 PAINS, and 0 BRENK alerts; no cytotoxicity or human PK exposure data are available.
