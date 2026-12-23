<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL120045 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Cmax Audit — `15pgdh_CHEMBL120045` (`CHEMBL120045`)

**Target:** `15pgdh` | **Phase:** Catalog (`max_phase`: None) | **Verdict:** **`PK_LOW_EXPOSURE`**

## 1. Identity & Live Database Coverage
- **ChEMBL ID:** `CHEMBL120045` (`pref_name`: None, `max_phase`: None)
- **PubChem CID:** `9798618` | **Synonyms:** UNII-WY74VSE2QY, WY74VSE2QY, MK 767 metabolite M11, 330861-58-0
- **InChIKey:** `SHAYUHMSKQKLFZ-UHFFFAOYSA-N`
- **ClinicalTrials.gov v2:** 0 studies
- **OpenFDA Drug Labels:** 0 records
- **EuropePMC (identifier/synonym search):** 0 hits
- **Human PK Parameters (Cmax, AUC, t1/2, fu, %F):** 0 human PK records available

## 2. RDKit Physicochemical & Structural Alert Profile
- **MW:** `353.3` Da | **ALogP:** `3.34` | **TPSA:** `75.63` A^2
- **HBD / HBA / RotB:** `2` / `3` / `5`
- **Lipinski Ro5 Violations:** `0` | **QED:** `0.8645`
- **RDKit PAINS Alerts:** None (0)
- **RDKit Brenk Alerts:** None (0)
- **ChEMBL Structural Alerts:** None (0)

## 3. Verified ChEMBL Bioactivity Summary
| Target / Organism | Type | Rel | Value | pChEMBL | Source |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Human PPARalpha / PPARgamma / PPARdelta (Gal4/transactivation) | IA / EC50 | — | Inactive / Not active | N/A | PMID:12904063, PMID:11738577 |

## 4. PK Reachability & Safety Assessment
Catalog carboxylic-acid benzamide annotated in PubChem as `MK 767 metabolite M11` (`UNII-WY74VSE2QY`, CID 9798618). In ChEMBL, all 5 bioactivity records show inactivity across human PPARalpha, PPARgamma, and PPARdelta (PMID:11738577, PMID:12904063). Direct queries for CHEMBL120045, UNII-WY74VSE2QY, and MK 767 metabolite M11 returned 0 ClinicalTrials.gov studies, 0 OpenFDA drug labels, and 0 EuropePMC PK records (and 0 hits for `"MK-767" AND "M11"` in EuropePMC). Despite favorable Ro5/QED metrics (MW 353.30, ALogP 3.34, TPSA 75.63 A^2, Ro5=0, QED 0.8645, 0 alerts), no human Cmax, fu, %F, or 15-PGDH activity data exist.