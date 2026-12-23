<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL120277 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Cmax Audit — `15pgdh_CHEMBL120277` (`CHEMBL120277`)

**Target:** `15pgdh` | **Phase:** Catalog (`max_phase`: None) | **Verdict:** **`PK_LOW_EXPOSURE`**

## 1. Identity & Live Database Coverage
- **ChEMBL ID:** `CHEMBL120277` (`pref_name`: None, `max_phase`: None)
- **PubChem CID:** `11254426` | **Synonyms:** SCHEMBL15074625
- **InChIKey:** `ALBQZTRBACOZBI-UHFFFAOYSA-N`
- **ClinicalTrials.gov v2:** 0 studies
- **OpenFDA Drug Labels:** 0 records
- **EuropePMC (identifier/synonym search):** 0 hits
- **Human PK Parameters (Cmax, AUC, t1/2, fu, %F):** 0 human PK records available

## 2. RDKit Physicochemical & Structural Alert Profile
- **MW:** `277.37` Da | **ALogP:** `3.7` | **TPSA:** `40.71` A^2
- **HBD / HBA / RotB:** `2` / `2` / `2`
- **Lipinski Ro5 Violations:** `0` | **QED:** `0.7496`
- **RDKit PAINS Alerts:** None (0)
- **RDKit Brenk Alerts:** None (0)
- **ChEMBL Structural Alerts:** None (0)

## 3. Verified ChEMBL Bioactivity Summary
| Target / Organism | Type | Rel | Value | pChEMBL | Source |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Staphylococcus aureus | MIC | `=` | 64.0 ug/mL (2x) | N/A | PMID:15214796 |
| Escherichia coli | MIC | `=` | 64.0 & 128.0 ug/mL | N/A | PMID:15214796 |

## 4. PK Reachability & Safety Assessment
Preclinical pyrazole derivative evaluated in an antibacterial DNA gyrase / topoisomerase IV series (PMID:15214796). All 4 ChEMBL bioactivities are weak antibacterial MICs (64–128 ug/mL, corresponding to ~231–461 uM at MW 277.37). Zero human trials (ClinicalTrials.gov: 0), zero FDA labels (OpenFDA: 0), and zero human PK/Cmax/fu/%F records exist. Compact fragment-like properties (MW 277.37, ALogP 3.70, TPSA 40.71 A^2, Ro5=0, QED 0.7496, 0 structural alerts), yet lacks any measured mammalian PK, metabolic stability, or 15-PGDH target validation.