<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL123764 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Cmax Audit: 15pgdh_CHEMBL123764 (CHEMBL123764)

**Verdict:** `PK_LOW_EXPOSURE`

## 1. Identity & Clinical / Regulatory Status
- **ChEMBL:** `CHEMBL123764` (`pref_name`: None, `max_phase`: None, `oral`: False)
- **PubChem:** CID 44346664 (InChIKey `QXCVZBAXCMOJRS-KRWDZBQOSA-N`, formula `C20H15F3N2O3`)
- **ClinicalTrials.gov v2:** 0 studies found
- **OpenFDA Drug Labels:** 0 records (HTTP 404)
- **EuropePMC (ID/InChIKey queries):** 0 / 0 hits
- **Human PK Parameters:** Cmax = none (0), fu = none (0), oral %F = none (0), t1/2 = none (0)

## 2. RDKit Physicochemical & Structural Alert Profile
- **MW:** 388.35 Da | **ALogP:** 4.28 | **TPSA:** 62.4 A2
- **HBD:** 1 | **HBA:** 3 | **RotB:** 4 | **Ro5 violations:** 0 | **QED:** 0.7259
- **Alerts:** PAINS: none (count=0); BRENK: none (count=0)

## 3. Verified ChEMBL Bioactivities (1 records)
- `CHEMBL249` (Substance-P receptor): IC50 = 2691.53 nM, pChEMBL=5.57 [CHEMBL1131095, PMID:9733486] — Binding affinity was measured against the Tachykinin receptor 1 in CHO-expressed hNK1 using [125I]SP.

## 4. PK Reachability & Safety Assessment
Preclinical catalog indole-oxazolidinedione with 0 human trials, 0 OpenFDA labels, and 0 human PK/Cmax/fu/%F data. ChEMBL contains a single weak off-target record: Substance-P receptor (CHEMBL249) IC50 = 2691.53 nM (pChEMBL=5.57, CHEMBL1131095, PMID:9733486). RDKit properties are drug-like (Ro5=0, QED=0.7259, 0 PAINS, 0 BRENK), but neither 15-PGDH inhibition nor systemic unbound exposure has been established.
