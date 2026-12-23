<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL120589 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Cmax Audit: 15pgdh_CHEMBL120589 (CHEMBL120589)

**Verdict:** `PK_LOW_EXPOSURE`

## 1. Identity & Clinical / Regulatory Status
- **ChEMBL:** `CHEMBL120589` (`pref_name`: None, `max_phase`: None, `oral`: False)
- **PubChem:** CID 44346550 (InChIKey `AMYNKJAEPXTVQR-QFIPXVFZSA-N`, formula `C22H25NO`)
- **ClinicalTrials.gov v2:** 0 studies found
- **OpenFDA Drug Labels:** 0 records (HTTP 404)
- **EuropePMC (ID/InChIKey queries):** 0 / 0 hits
- **Human PK Parameters:** Cmax = none (0), fu = none (0), oral %F = none (0), t1/2 = none (0)

## 2. RDKit Physicochemical & Structural Alert Profile
- **MW:** 319.45 Da | **ALogP:** 4.54 | **TPSA:** 35.25 A2
- **HBD:** 1 | **HBA:** 2 | **RotB:** 6 | **Ro5 violations:** 0 | **QED:** 0.7235
- **Alerts:** PAINS: none (count=0); BRENK: none (count=0)

## 3. Verified ChEMBL Bioactivities (1 records)
- `CHEMBL249` (Substance-P receptor): IC50 = 2344.23 nM, pChEMBL=5.63 [CHEMBL1131095, PMID:9733486] — Binding affinity was measured against the Tachykinin receptor 1 in CHO-expressed hNK1 using [125I]SP.

## 4. PK Reachability & Safety Assessment
Preclinical catalog primary amine with 0 human trials, 0 OpenFDA labels, and 0 human PK/Cmax/fu/%F data. ChEMBL contains a single weak off-target record: Substance-P receptor (CHEMBL249) IC50 = 2344.23 nM (pChEMBL=5.63, CHEMBL1131095, PMID:9733486). RDKit shows Ro5=0, QED=0.7235, 0 PAINS, and 0 BRENK alerts; while low TPSA (35.25 A2) and high ALogP (4.54) warrant aminergic/hERG profiling, no human PK data exist.
