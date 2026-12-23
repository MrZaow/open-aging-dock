<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL4300972 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Cmax Audit — `15pgdh_CHEMBL4300972` (`CHEMBL4300972`)

**Target:** `15pgdh` | **Phase:** Catalog (`max_phase`: None) | **Verdict:** **`PK_LOW_EXPOSURE`**

## 1. Identity & Live Database Coverage
- **ChEMBL ID:** `CHEMBL4300972` (`pref_name`: None, `max_phase`: None)
- **PubChem CID:** `145946926` | **Synonyms:** CHEMBL4127295, BDBM50272609
- **InChIKey:** `BDCLEXSIIWFCSP-VQIMIIECSA-N`
- **ClinicalTrials.gov v2:** 0 studies
- **OpenFDA Drug Labels:** 0 records
- **EuropePMC (identifier/synonym search):** 0 hits
- **Human PK Parameters (Cmax, AUC, t1/2, fu, %F):** 0 human PK records available

## 2. RDKit Physicochemical & Structural Alert Profile
- **MW:** `360.46` Da | **ALogP:** `4.47` | **TPSA:** `52.57` A^2
- **HBD / HBA / RotB:** `2` / `3` / `5`
- **Lipinski Ro5 Violations:** `0` | **QED:** `0.7049`
- **RDKit PAINS Alerts:** None (0)
- **RDKit Brenk Alerts:** None (0)
- **ChEMBL Structural Alerts:** None (0)

## 3. Verified ChEMBL Bioactivity Summary
| Target / Organism | Type | Rel | Value | pChEMBL | Source |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Human Extracellular calcium-sensing receptor (CaSR, via 2HCl salt CHEMBL4127295) | EC50 | `=` | 8800.0 nM | N/A | PMID:29724589 |
| ADMET CLH (HLM / RLM) & CYP2D6 Inhibition (0.1/1/10 uM) & Rat CaSR IC50 (via CHEMBL4127295) | CLH / Inhibition / IC50 | — | Not Determined (6 records) | N/A | PMID:29724589 |

## 4. PK Reachability & Safety Assessment
Preclinical carboxylic acid analogue from the evocalcet discovery paper (PMID:29724589). Free base CHEMBL4300972 has 0 direct ChEMBL bioactivities; its dihydrochloride salt CHEMBL4127295 (PubChem CID 145946926 cross-referenced to both) has 7 ChEMBL records: weak human CaSR agonism (EC50 = 8800.0 nM) and 6 `Not Determined` entries for HLM/RLM CLH, CYP2D6 inhibition, and rat CaSR IC50. Zero human trials (ClinicalTrials.gov: 0), zero FDA labels (OpenFDA: 0), and zero human PK/Cmax/fu/%F measurements. RDKit profile: MW 360.46, ALogP 4.47, TPSA 52.57 A^2, Ro5=0, QED 0.7049, 0 PAINS/Brenk/ChEMBL alerts.