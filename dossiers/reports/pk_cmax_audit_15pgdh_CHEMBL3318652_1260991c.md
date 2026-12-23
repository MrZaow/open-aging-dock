<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL3318652 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Cmax Audit — `15pgdh_CHEMBL3318652` (`CHEMBL3318652`)

**Target:** `15pgdh` | **Phase:** Catalog (`max_phase`: None) | **Verdict:** **`PK_LOW_EXPOSURE`**

## 1. Identity & Live Database Coverage
- **ChEMBL ID:** `CHEMBL3318652` (`pref_name`: None, `max_phase`: None)
- **PubChem CID:** `118709027` | **Synonyms:** None beyond ChEMBL ID
- **InChIKey:** `YCLIBKBZQTZSLD-UHFFFAOYSA-N`
- **ClinicalTrials.gov v2:** 0 studies
- **OpenFDA Drug Labels:** 0 records
- **EuropePMC (identifier/synonym search):** 0 hits
- **Human PK Parameters (Cmax, AUC, t1/2, fu, %F):** 0 human PK records available

## 2. RDKit Physicochemical & Structural Alert Profile
- **MW:** `291.35` Da | **ALogP:** `3.62` | **TPSA:** `46.92` A^2
- **HBD / HBA / RotB:** `1` / `2` / `3`
- **Lipinski Ro5 Violations:** `0` | **QED:** `0.8009`
- **RDKit PAINS Alerts:** None (0)
- **RDKit Brenk Alerts:** None (0)
- **ChEMBL Structural Alerts:** None (0)

## 3. Verified ChEMBL Bioactivity Summary
| Target / Organism | Type | Rel | Value | pChEMBL | Source |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Rat FAAH deltaTM mutant (target Unchecked) | Ki | `>` | 5000.0 nM | N/A | PMID:30879861 |
| Physicochemical / chromatographic | Retention_time | `=` | 3.907 min | N/A | PMID:25037918 |

## 4. PK Reachability & Safety Assessment
Preclinical N-acyl pyrazole library compound (PMID:25037918) tested as a negative/weak control against recombinant rat FAAH (Ki > 5000.0 nM, PMID:30879861), plus a chromatographic retention time record (3.907 min). Zero human trials (ClinicalTrials.gov: 0), zero FDA labels (OpenFDA: 0), and zero human PK/Cmax/fu/%F data. RDKit profile: MW 291.35, ALogP 3.62, TPSA 46.92 A^2, Ro5=0, QED 0.8009, 0 PAINS/Brenk/ChEMBL alerts; note that N-acyl pyrazole carbamates/ureas require plasma/buffer hydrolytic stability verification prior to in vivo dosing.