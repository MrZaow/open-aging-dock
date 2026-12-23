<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL3318501 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Cmax Audit — `15pgdh_CHEMBL3318501` (`CHEMBL3318501`)

**Target:** `15pgdh` | **Phase:** Catalog (`max_phase`: None) | **Verdict:** **`PK_LOW_EXPOSURE`**

## 1. Identity & Live Database Coverage
- **ChEMBL ID:** `CHEMBL3318501` (`pref_name`: None, `max_phase`: None)
- **PubChem CID:** `118708950` | **Synonyms:** BDBM50052267
- **InChIKey:** `BDLCGOWRHZNIQH-UHFFFAOYSA-N`
- **ClinicalTrials.gov v2:** 0 studies
- **OpenFDA Drug Labels:** 0 records
- **EuropePMC (identifier/synonym search):** 0 hits
- **Human PK Parameters (Cmax, AUC, t1/2, fu, %F):** 0 human PK records available

## 2. RDKit Physicochemical & Structural Alert Profile
- **MW:** `328.41` Da | **ALogP:** `4.98` | **TPSA:** `37.3` A^2
- **HBD / HBA / RotB:** `1` / `3` / `4`
- **Lipinski Ro5 Violations:** `0` | **QED:** `0.8603`
- **RDKit PAINS Alerts:** None (0)
- **RDKit Brenk Alerts:** None (0)
- **ChEMBL Structural Alerts:** Ketone (MLSMR)

## 3. Verified ChEMBL Bioactivity Summary
| Target / Organism | Type | Rel | Value | pChEMBL | Source |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Human L-lactate dehydrogenase A chain (LDHA) | IC50 | `>` | 100000.0 nM | N/A | PMID:25037916 |

## 4. PK Reachability & Safety Assessment
Preclinical 3-hydroxy-2-mercaptocyclohex-2-enone tested against human recombinant LDHA (IC50 > 100000.0 nM, inactive, PMID:25037916). Zero human trials (ClinicalTrials.gov: 0), zero FDA labels (OpenFDA: 0), and zero human PK/Cmax/fu/%F measurements. RDKit descriptors: MW 328.41, ALogP 4.98, TPSA 37.30 A^2, Ro5=0, QED 0.8603, 0 RDKit PAINS/Brenk alerts; ChEMBL logs 1 MLSMR `Ketone` alert (enolized 1,3-dicarbonyl / alpha,beta-unsaturated thioether motif requiring GSH reactivity check). High lipophilicity near the Ro5 boundary (ALogP 4.98) and absence of any PK/stability data preclude assuming systemic exposure.