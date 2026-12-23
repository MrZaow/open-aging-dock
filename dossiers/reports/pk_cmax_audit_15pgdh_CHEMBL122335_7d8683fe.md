<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL122335 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Cmax Audit — `15pgdh_CHEMBL122335` (`CHEMBL122335`)

**Target:** `15pgdh` | **Phase:** Catalog (`max_phase`: None) | **Verdict:** **`PK_LOW_EXPOSURE`**

## 1. Identity & Live Database Coverage
- **ChEMBL ID:** `CHEMBL122335` (`pref_name`: None, `max_phase`: None)
- **PubChem CID:** `44347842` | **Synonyms:** 3-Benzyl-naphthalen-2-ol, BDBM50012675
- **InChIKey:** `VRGRWORBSZRBEB-UHFFFAOYSA-N`
- **ClinicalTrials.gov v2:** 0 studies
- **OpenFDA Drug Labels:** 0 records
- **EuropePMC (identifier/synonym search):** 0 hits
- **Human PK Parameters (Cmax, AUC, t1/2, fu, %F):** 0 human PK records available

## 2. RDKit Physicochemical & Structural Alert Profile
- **MW:** `234.3` Da | **ALogP:** `4.14` | **TPSA:** `20.23` A^2
- **HBD / HBA / RotB:** `1` / `1` / `2`
- **Lipinski Ro5 Violations:** `0` | **QED:** `0.7063`
- **RDKit PAINS Alerts:** None (0)
- **RDKit Brenk Alerts:** None (0)
- **ChEMBL Structural Alerts:** None (0)

## 3. Verified ChEMBL Bioactivity Summary
| Target / Organism | Type | Rel | Value | pChEMBL | Source |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Rat Polyunsaturated fatty acid 5-lipoxygenase (5-LOX) | IC50 | `=` | 7200.0 nM | 5.14 | PMID:2104936 |
| Bovine Cyclooxygenase (BSV cell line) | IC50 | `=` | 35000.0 nM | 4.46 | PMID:2104936 |
| Mus musculus (AA ear edema, 100 ug topical) | Inhibition | `=` | 33.0 % | N/A | PMID:2104936 |

## 4. PK Reachability & Safety Assessment
Preclinical 3-benzyl-2-naphthol evaluated alongside 1-naphthol analogues in PMID:2104936, showing weak micromolar inhibition of rat 5-LOX (IC50 = 7200.0 nM) and bovine COX (IC50 = 35000.0 nM), plus 33.0% topical mouse ear edema inhibition at 100 ug. Zero human trials (ClinicalTrials.gov: 0), zero FDA labels (OpenFDA: 0), and zero human PK/Cmax/fu/%F data. Small lipophilic scaffold (MW 234.30, ALogP 4.14, TPSA 20.23 A^2, Ro5=0, QED 0.7063, 0 PAINS/Brenk/ChEMBL alerts) with unverified human systemic PK and expected phenolic glucuronidation.