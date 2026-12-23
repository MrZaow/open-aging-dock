<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL123604 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Cmax Audit — `15pgdh_CHEMBL123604` (`CHEMBL123604`)

**Target:** `15pgdh` | **Phase:** Catalog (`max_phase`: None) | **Verdict:** **`PK_LOW_EXPOSURE`**

## 1. Identity & Live Database Coverage
- **ChEMBL ID:** `CHEMBL123604` (`pref_name`: None, `max_phase`: None)
- **PubChem CID:** `44347807` | **Synonyms:** 2-Phenethyl-naphthalen-1-ol, SCHEMBL9220181, SCHEMBL29714011, BDBM50012718
- **InChIKey:** `AWIJHZIZSALXDG-UHFFFAOYSA-N`
- **ClinicalTrials.gov v2:** 0 studies
- **OpenFDA Drug Labels:** 0 records
- **EuropePMC (identifier/synonym search):** 0 hits
- **Human PK Parameters (Cmax, AUC, t1/2, fu, %F):** 0 human PK records available

## 2. RDKit Physicochemical & Structural Alert Profile
- **MW:** `248.33` Da | **ALogP:** `4.33` | **TPSA:** `20.23` A^2
- **HBD / HBA / RotB:** `1` / `1` / `3`
- **Lipinski Ro5 Violations:** `0` | **QED:** `0.7311`
- **RDKit PAINS Alerts:** None (0)
- **RDKit Brenk Alerts:** None (0)
- **ChEMBL Structural Alerts:** None (0)

## 3. Verified ChEMBL Bioactivity Summary
| Target / Organism | Type | Rel | Value | pChEMBL | Source |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Rat Polyunsaturated fatty acid 5-lipoxygenase (5-LOX) | IC50 | `=` | 140.0 nM (2x) | 6.85 | PMID:2104936 |
| Mus musculus (AA ear edema, 100 ug topical) | Inhibition | `=` | 69.0 % | N/A | PMID:2104936 |

## 4. PK Reachability & Safety Assessment
Preclinical 2-phenethyl-1-naphthol synthesized as a topical 5-lipoxygenase inhibitor (rat RBL-1 / cytosolic 5-LOX IC50 = 140.0 nM; mouse arachidonic acid ear edema 69.0% inhibition at 100 ug, PMID:2104936). Zero human trials (ClinicalTrials.gov: 0), zero FDA labels (OpenFDA: 0), and zero human PK/Cmax/fu/%F records. Low-MW lipophilic naphthol (MW 248.33, ALogP 4.33, TPSA 20.23 A^2, Ro5=0, QED 0.7311, 0 RDKit PAINS/Brenk/ChEMBL alerts), but phenolic 1-naphthol scaffolds carry rapid Phase II glucuronidation/sulfation clearance and redox liabilities with no systemic human PK established.