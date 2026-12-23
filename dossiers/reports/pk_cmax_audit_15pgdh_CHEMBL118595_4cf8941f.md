<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL118595 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Cmax Audit — `15pgdh_CHEMBL118595` (`CHEMBL118595`)

**Target:** `15pgdh` | **Phase:** Catalog (`max_phase`: None) | **Verdict:** **`PK_LOW_EXPOSURE`**

## 1. Identity & Live Database Coverage
- **ChEMBL ID:** `CHEMBL118595` (`pref_name`: None, `max_phase`: None)
- **PubChem CID:** `1307424` | **Synonyms:** ZINC1132687, 137979-45-4, ZINC01132687, MLS001183905
- **InChIKey:** `FMHUWDDFCIGSCN-UHFFFAOYSA-N`
- **ClinicalTrials.gov v2:** 0 studies
- **OpenFDA Drug Labels:** 0 records
- **EuropePMC (identifier/synonym search):** 0 hits
- **Human PK Parameters (Cmax, AUC, t1/2, fu, %F):** 0 human PK records available

## 2. RDKit Physicochemical & Structural Alert Profile
- **MW:** `356.43` Da | **ALogP:** `4.53` | **TPSA:** `49.41` A^2
- **HBD / HBA / RotB:** `1` / `2` / `3`
- **Lipinski Ro5 Violations:** `0` | **QED:** `0.7494`
- **RDKit PAINS Alerts:** None (0)
- **RDKit Brenk Alerts:** None (0)
- **ChEMBL Structural Alerts:** None (0)

## 3. Verified ChEMBL Bioactivity Summary
| Target / Organism | Type | Rel | Value | pChEMBL | Source |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Rat Vasopressin V2 receptor | IC50 | `=` | 40000.0 nM | 4.40 | PMID:8784453 |
| Rat Vasopressin V1a receptor | IC50 | `>` | 100000.0 nM | N/A | PMID:8784453 |
| Ataxin-2 (PubChem qHTS, inconclusive) | Potency | `=` | 158.5 nM | N/A | ChEMBL1201862 |
| Plasmodium falciparum (96h active / 48h inconclusive) | Potency | `=` | 4653.5 / 6573.3 nM | N/A | ChEMBL1201862 |
| GLP-1R / Beta-lactamase / APOBEC-3G / others (25 PubChem qHTS) | Potency | `=` | 2818.4 - 100000.0 nM | N/A | ChEMBL1201862 |

## 4. PK Reachability & Safety Assessment
Preclinical tetrahydro-benzazepine amide from a vasopressin V2 receptor antagonist series (rat V2R IC50 = 40000.0 nM, V1aR IC50 > 100000.0 nM, PMID:8784453), plus 27 PubChem BioAssay qHTS records (including inconclusive Ataxin-2 Potency = 158.5 nM and micromolar/inconclusive hits from 2818.4 to 100000.0 nM). Zero human trials (ClinicalTrials.gov: 0), zero FDA labels (OpenFDA: 0), and zero human PK/Cmax/fu/%F data. RDKit profile: MW 356.43, ALogP 4.53, TPSA 49.41 A^2, Ro5=0, QED 0.7494, 0 PAINS/Brenk/ChEMBL alerts.