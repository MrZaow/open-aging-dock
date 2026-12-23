<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL37446 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Cmax Audit: 15pgdh_CHEMBL37446 (CHEMBL37446)

**Verdict:** `PK_LOW_EXPOSURE`

## 1. Identity & Clinical / Regulatory Status
- **ChEMBL:** `CHEMBL37446` (`pref_name`: None, `max_phase`: None, `oral`: False)
- **PubChem:** CID 10521843 (InChIKey `QTFOYIFTXHRBDC-UHFFFAOYSA-N`, formula `C23H30N2O`)
- **ClinicalTrials.gov v2:** 0 studies found
- **OpenFDA Drug Labels:** 0 records (HTTP 404)
- **EuropePMC (ID/InChIKey queries):** 0 / 0 hits
- **Human PK Parameters:** Cmax = none (0), fu = none (0), oral %F = none (0), t1/2 = none (0)

## 2. RDKit Physicochemical & Structural Alert Profile
- **MW:** 350.51 Da | **ALogP:** 4.2 | **TPSA:** 32.34 A2
- **HBD:** 1 | **HBA:** 2 | **RotB:** 7 | **Ro5 violations:** 0 | **QED:** 0.7593
- **Alerts:** PAINS: none (count=0); BRENK: Aliphatic_long_chain (count=1)

## 3. Verified ChEMBL Bioactivities (1 records)
- `CHEMBL3399` (Sodium channel protein type 2 subunit alpha): IC50 = 4600.0 nM, pChEMBL=5.34 [CHEMBL1129544, PMID:8691482] — Inhibitory activity against type IIA sodium channel in CNaIIA-1 cell line expressed in CHO cells

## 4. PK Reachability & Safety Assessment
Preclinical catalog diphenylacetamide (PD189164) with 0 human trials, 0 OpenFDA labels, and 0 human PK/Cmax/fu/%F data. ChEMBL records 1 micromolar off-target measurement: type IIA sodium channel (CHEMBL3399, NaV1.2) IC50 = 4600.0 nM (pChEMBL=5.34, CHEMBL1129544, PMID:8691482). RDKit shows Ro5=0, QED=0.7593, 0 PAINS, and 1 BRENK flag (Aliphatic_long_chain). While low TPSA (32.34 A2) and NaV1.2 blockade warrant cardiac NaV1.5/hERG counter-screening, potency is micromolar and no cytotoxicity or human PK data exist.
