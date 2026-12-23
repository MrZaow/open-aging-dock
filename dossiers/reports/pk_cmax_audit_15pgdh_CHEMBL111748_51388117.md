<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL111748 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Cmax Audit — `15pgdh_CHEMBL111748` (`CHEMBL111748`)

**Target:** `15pgdh` | **Phase:** Catalog (`max_phase`: None) | **Verdict:** **`PK_LOW_EXPOSURE`**

## 1. Identity & Live Database Coverage
- **ChEMBL ID:** `CHEMBL111748` (`pref_name`: None, `max_phase`: None)
- **PubChem CID:** `11724392` | **Synonyms:** BDBM50470003
- **InChIKey:** `BFHKOOCZAHZTMJ-UHFFFAOYSA-N`
- **ClinicalTrials.gov v2:** 0 studies
- **OpenFDA Drug Labels:** 0 records
- **EuropePMC (identifier/synonym search):** 0 hits
- **Human PK Parameters (Cmax, AUC, t1/2, fu, %F):** 0 human PK records available

## 2. RDKit Physicochemical & Structural Alert Profile
- **MW:** `333.43` Da | **ALogP:** `4.14` | **TPSA:** `38.33` A^2
- **HBD / HBA / RotB:** `1` / `2` / `7`
- **Lipinski Ro5 Violations:** `0` | **QED:** `0.7056`
- **RDKit PAINS Alerts:** None (0)
- **RDKit Brenk Alerts:** None (0)
- **ChEMBL Structural Alerts:** None (0)

## 3. Verified ChEMBL Bioactivity Summary
| Target / Organism | Type | Rel | Value | pChEMBL | Source |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Ovine Melatonin receptor (pars tuberalis) | Kd | `=` | 9.62E-7 (unitless in ChEMBL, 962 nM M) | N/A | PMID:7932550 |
| Ovine Melatonin receptor (pars tuberalis) | IC50 | `=` | 2610.0 nM | 5.58 | PMID:7932550 |
| Ovine Melatonin receptor | cAMP index / Activity | `=` | 0.0 / Not active (10 uM) | N/A | PMID:7932550 |

## 4. PK Reachability & Safety Assessment
Preclinical N-naphthylethyl amide evaluated on ovine pars tuberalis melatonin receptors (Kd = 9.62E-7 [units blank in ChEMBL], IC50 = 2610.0 nM, antagonist/intrinsic activity assays inactive, PMID:7932550). Zero human trials (ClinicalTrials.gov: 0), zero FDA drug labels (OpenFDA: 0), and zero human PK/Cmax/fu/%F data. RDKit profile shows MW 333.43, ALogP 4.14, TPSA 38.33 A^2, RotB 7, Ro5=0, QED 0.7056, with 0 PAINS/Brenk/ChEMBL alerts. Because there are no human or in vivo PK parameters and only micromolar ovine receptor binding, human systemic exposure is unestablished.