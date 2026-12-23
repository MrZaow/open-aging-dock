<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL58486 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Cmax Audit — `15pgdh_CHEMBL58486` (`CHEMBL58486`)

**Target:** `15pgdh` | **Phase:** Catalog (`max_phase`: None) | **Verdict:** **`PK_LOW_EXPOSURE`**

## 1. Identity & Live Database Coverage
- **ChEMBL ID:** `CHEMBL58486` (`pref_name`: None, `max_phase`: None)
- **PubChem CID:** `135987662` | **Synonyms:** BDBM50102197, 4-[6-(Isobutyl-methyl-amino)-4-phenyl-pyridin-2-yl]-2-methyl-phenol
- **InChIKey:** `BFQHXILWHBWRRV-UHFFFAOYSA-N`
- **ClinicalTrials.gov v2:** 0 studies
- **OpenFDA Drug Labels:** 0 records
- **EuropePMC (identifier/synonym search):** 0 hits
- **Human PK Parameters (Cmax, AUC, t1/2, fu, %F):** 0 human PK records available

## 2. RDKit Physicochemical & Structural Alert Profile
- **MW:** `346.47` Da | **ALogP:** `5.52` | **TPSA:** `36.36` A^2
- **HBD / HBA / RotB:** `1` / `3` / `5`
- **Lipinski Ro5 Violations:** `1` | **QED:** `0.6604`
- **RDKit PAINS Alerts:** None (0)
- **RDKit Brenk Alerts:** None (0)
- **ChEMBL Structural Alerts:** None (0)

## 3. Verified ChEMBL Bioactivity Summary
| Target / Organism | Type | Rel | Value | pChEMBL | Source |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Human Estrogen receptor (alpha) | Ki | `=` | 210.0 nM | 6.68 | PMID:11459665 |
| Human Estrogen receptor beta | Ki | `=` | 660.0 nM | 6.18 | PMID:11459665 |

## 4. PK Reachability & Safety Assessment
Preclinical 2-amino-4,6-diarylpyridine ligand with sub-micromolar affinity for human Estrogen receptor alpha (Ki = 210.0 nM) and Estrogen receptor beta (Ki = 660.0 nM) in [3H]17-beta-estradiol displacement assays (PMID:11459665). Zero human trials (ClinicalTrials.gov: 0), zero FDA labels (OpenFDA: 0), and zero human PK/Cmax/fu/%F records. Violates Lipinski Ro5 on lipophilicity (ALogP = 5.52 > 5, TPSA = 36.36 A^2, MW = 346.47, QED = 0.6604), predicting low aqueous solubility, high plasma protein binding, and high first-pass clearance risk alongside endocrine receptor off-target binding.