<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL106417 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Cmax Audit — `15pgdh_CHEMBL106417` (`CHEMBL106417`)

**Target:** `15pgdh` | **Phase:** Catalog (`max_phase`: None) | **Verdict:** **`PK_LOW_EXPOSURE`**

## 1. Identity & Live Database Coverage
- **ChEMBL ID:** `CHEMBL106417` (`pref_name`: None, `max_phase`: None)
- **PubChem CID:** `15737995` | **Synonyms:** DTXSID70875429, 1-(4-fluorophenyl)-1-[4-(pyridin-4-yl)phenyl]-2-(pyrrolidin-1-yl)ethan-1-ol, 142657-54-3, Pyrrolidine-1-ethanol, a-(4-fluorophenyl)-a-[4-(
- **InChIKey:** `FWXGGSLWJRYADG-UHFFFAOYSA-N`
- **ClinicalTrials.gov v2:** 0 studies
- **OpenFDA Drug Labels:** 0 records
- **EuropePMC (identifier/synonym search):** 0 hits
- **Human PK Parameters (Cmax, AUC, t1/2, fu, %F):** 0 human PK records available

## 2. RDKit Physicochemical & Structural Alert Profile
- **MW:** `362.45` Da | **ALogP:** `4.22` | **TPSA:** `36.36` A^2
- **HBD / HBA / RotB:** `1` / `3` / `5`
- **Lipinski Ro5 Violations:** `0` | **QED:** `0.7383`
- **RDKit PAINS Alerts:** None (0)
- **RDKit Brenk Alerts:** None (0)
- **ChEMBL Structural Alerts:** benzhydrol (MLSMR)

## 3. Verified ChEMBL Bioactivity Summary
| Target / Organism | Type | Rel | Value | pChEMBL | Source |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Mus musculus (PMA ear edema, 100 ug topical) | Inhibition | `=` | 24.0 % | N/A | PMID:1507204 |
| Physicochemical measurement | LogP | `=` | 3.84 | N/A | PMID:1507204 |

## 4. PK Reachability & Safety Assessment
Preclinical 1-(pyridylphenyl)-1-phenyl-2-(pyrrolidin-1-yl)ethanol from a topical anti-inflammatory series (PMID:1507204), showing only 24.0% inhibition in a murine PMA ear edema model at 100 ug and measured LogP = 3.84. Zero human trials (ClinicalTrials.gov: 0), zero FDA labels (OpenFDA: 0), and zero human PK/Cmax/fu/%F data. RDKit descriptors: MW 362.45, ALogP 4.22, TPSA 36.36 A^2, Ro5=0, QED 0.7383, 0 PAINS/Brenk; ChEMBL flags 1 MLSMR `benzhydrol` alert. Only topical murine screening is documented, with no systemic human PK or 15-PGDH activity.