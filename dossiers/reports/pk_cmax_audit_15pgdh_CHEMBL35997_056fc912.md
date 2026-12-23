<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL35997 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Cmax Audit — `15pgdh_CHEMBL35997` (`CHEMBL35997`)

**Target:** `15pgdh` | **Phase:** Catalog (`max_phase`: None) | **Verdict:** **`PK_LOW_EXPOSURE`**

## 1. Identity & Live Database Coverage
- **ChEMBL ID:** `CHEMBL35997` (`pref_name`: None, `max_phase`: None)
- **PubChem CID:** `220047` | **Synonyms:** 20787-49-9, 4-[4-(4-carboxybenzoyl)benzoyl]benzoic acid, Benzoic acid, 4,4'-(1,4-phenylenedicarbonyl)bis-, 1,4-BIS(4-CARBOXYBENZOYL)BENZENE
- **InChIKey:** `NQTSEFRXDSPIJI-UHFFFAOYSA-N`
- **ClinicalTrials.gov v2:** 0 studies
- **OpenFDA Drug Labels:** 0 records
- **EuropePMC (identifier/synonym search):** 0 hits
- **Human PK Parameters (Cmax, AUC, t1/2, fu, %F):** 0 human PK records available

## 2. RDKit Physicochemical & Structural Alert Profile
- **MW:** `374.35` Da | **ALogP:** `3.55` | **TPSA:** `108.74` A^2
- **HBD / HBA / RotB:** `2` / `4` / `6`
- **Lipinski Ro5 Violations:** `0` | **QED:** `0.6389`
- **RDKit PAINS Alerts:** None (0)
- **RDKit Brenk Alerts:** None (0)
- **ChEMBL Structural Alerts:** Ketone (MLSMR)

## 3. Verified ChEMBL Bioactivity Summary
| Target / Organism | Type | Rel | Value | pChEMBL | Source |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Human 3-oxo-5-alpha-steroid 4-dehydrogenase 2 (5AR2) | Ki | `=` | 1000.0 nM | 6.00 | PMID:7837223 |
| Mouse Bile acid receptor (FXR) | Activity | — | Not active (up to 100 uM) | N/A | PMID:22018919 |

## 4. PK Reachability & Safety Assessment
Preclinical dicarboxylic acid di-benzophenone (NSC2269; PubChem CID 220047) studied as a human steroid 5-alpha-reductase type 2 inhibitor (Ki = 1000.0 nM, PMID:7837223) and inactive up to 100 uM on mouse FXR (PMID:22018919). Zero human trials (ClinicalTrials.gov: 0), zero FDA drug labels (OpenFDA: 0), and zero human PK/Cmax/fu/%F measurements. Carries 1 ChEMBL MLSMR structural alert (`Ketone` from the diaryl ketone motif; 0 RDKit PAINS/Brenk). Dual carboxylic acids yield high TPSA (108.74 A^2) and strong ionization at physiological pH, which combined with 0 PK data indicates unverified systemic/intracellular exposure and a micromolar 5AR2 off-target.