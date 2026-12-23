<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL115903 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Cmax Audit — `15pgdh_CHEMBL115903` (`CHEMBL115903`)

**Target:** `15pgdh` | **Phase:** Catalog (`max_phase`: None) | **Verdict:** **`PK_LOW_EXPOSURE`**

## 1. Identity & Live Database Coverage
- **ChEMBL ID:** `CHEMBL115903` (`pref_name`: None, `max_phase`: None)
- **PubChem CID:** `21986274` | **Synonyms:** 3-Benzyl-5-(3-chloro-phenyl)-3-methyl-1,3-dihydro-indol-2-one, SCHEMBL6013854, VJEWIKPUMZOACV-UHFFFAOYSA-N, BDBM50121175
- **InChIKey:** `VJEWIKPUMZOACV-UHFFFAOYSA-N`
- **ClinicalTrials.gov v2:** 0 studies
- **OpenFDA Drug Labels:** 0 records
- **EuropePMC (identifier/synonym search):** 0 hits
- **Human PK Parameters (Cmax, AUC, t1/2, fu, %F):** 0 human PK records available

## 2. RDKit Physicochemical & Structural Alert Profile
- **MW:** `347.85` Da | **ALogP:** `5.46` | **TPSA:** `29.1` A^2
- **HBD / HBA / RotB:** `1` / `1` / `3`
- **Lipinski Ro5 Violations:** `1` | **QED:** `0.6693`
- **RDKit PAINS Alerts:** None (0)
- **RDKit Brenk Alerts:** None (0)
- **ChEMBL Structural Alerts:** None (0)

## 3. Verified ChEMBL Bioactivity Summary
| Target / Organism | Type | Rel | Value | pChEMBL | Source |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Progesterone receptor (T47D cell assay) | IC50 | `=` | 267.0 nM | 6.57 | PMID:12419390 |

## 4. PK Reachability & Safety Assessment
Preclinical 3,3-disubstituted-5-aryloxindole progesterone receptor antagonist with IC50 = 267.0 nM in T47D cells (PMID:12419390). Zero human trials (ClinicalTrials.gov: 0), zero FDA labels (OpenFDA: 0), and zero human PK/Cmax/fu/%F parameters. Violates Lipinski Ro5 on lipophilicity (ALogP = 5.46 > 5, TPSA = 29.10 A^2, MW = 347.85, QED = 0.6693; 0 structural alerts), indicating poor solubility and high non-specific/plasma protein binding risk in addition to sub-micromolar nuclear receptor antagonism.