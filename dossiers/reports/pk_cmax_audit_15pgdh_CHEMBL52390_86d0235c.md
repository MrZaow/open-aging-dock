<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL52390 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Cmax Audit: 15pgdh_CHEMBL52390 (CHEMBL52390)

**Verdict:** `PK_LOW_EXPOSURE`

## 1. Identity & Clinical / Regulatory Status
- **ChEMBL:** `CHEMBL52390` (`pref_name`: None, `max_phase`: None, `oral`: False)
- **PubChem:** CID 10904155 (InChIKey `CYUSVHNZKWRSMW-UHFFFAOYSA-N`, formula `C21H21N3O2`)
- **ClinicalTrials.gov v2:** 0 studies found
- **OpenFDA Drug Labels:** 0 records (HTTP 404)
- **EuropePMC (ID/InChIKey queries):** 0 / 0 hits
- **Human PK Parameters:** Cmax = none (0), fu = none (0), oral %F = none (0), t1/2 = none (0)

## 2. RDKit Physicochemical & Structural Alert Profile
- **MW:** 347.42 Da | **ALogP:** 3.26 | **TPSA:** 65.2 A2
- **HBD:** 2 | **HBA:** 2 | **RotB:** 6 | **Ro5 violations:** 0 | **QED:** 0.6723
- **Alerts:** PAINS: none (count=0); BRENK: hydantoin (count=1)

## 3. Verified ChEMBL Bioactivities (2 records)
- `CHEMBL218` (Cannabinoid receptor 1): Displacement = 44.3 % [CHEMBL1135925, PMID:11960486] — Percent displacement of [3H]-SR-141716A, by compound at 10 uM, in transfected CHO cells expressing the human cannabinoid receptor 1.
- `CHEMBL2362975` (No relevant target): CLIP = 2.8 [CHEMBL1135925, PMID:11960486] — Lipophilicity (RP-HPLC)

## 4. PK Reachability & Safety Assessment
Preclinical catalog 3-alkyl-5-arylimidazolidinedione (hydantoin) with 0 human trials, 0 OpenFDA labels, and 0 human PK/Cmax/fu/%F data. ChEMBL shows weak Cannabinoid CB1 receptor (CHEMBL218) binding (44.3% displacement at 10 uM, CHEMBL1135925, PMID:11960486) and RP-HPLC lipophilicity CLIP=2.8. RDKit shows Ro5=0, QED=0.6723, 0 PAINS, and 1 BRENK flag (hydantoin); no cytotoxicity or human PK exists.
