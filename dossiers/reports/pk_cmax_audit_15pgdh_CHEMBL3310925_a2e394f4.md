<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL3310925 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Cmax Audit — `15pgdh_CHEMBL3310925` (`CHEMBL3310925`)

**Target:** `15pgdh` | **Phase:** Catalog (`max_phase`: None) | **Verdict:** **`PK_LOW_EXPOSURE`**

## 1. Identity & Live Database Coverage
- **ChEMBL ID:** `CHEMBL3310925` (`pref_name`: None, `max_phase`: None)
- **PubChem CID:** `118706901` | **Synonyms:** None beyond ChEMBL ID
- **InChIKey:** `BRZWCURSKFUARD-UHFFFAOYSA-N`
- **ClinicalTrials.gov v2:** 0 studies
- **OpenFDA Drug Labels:** 0 records
- **EuropePMC (identifier/synonym search):** 0 hits
- **Human PK Parameters (Cmax, AUC, t1/2, fu, %F):** 0 human PK records available

## 2. RDKit Physicochemical & Structural Alert Profile
- **MW:** `373.42` Da | **ALogP:** `3.77` | **TPSA:** `101.02` A^2
- **HBD / HBA / RotB:** `3` / `4` / `3`
- **Lipinski Ro5 Violations:** `0` | **QED:** `0.6503`
- **RDKit PAINS Alerts:** None (0)
- **RDKit Brenk Alerts:** None (0)
- **ChEMBL Structural Alerts:** None (0)

## 3. Verified ChEMBL Bioactivity Summary
| Target / Organism | Type | Rel | Value | pChEMBL | Source |
| :--- | :--- | :--- | :--- | :--- | :--- |
| 3-phosphoinositide-dependent protein kinase 1 (PDK1) | Inhibition | `=` | 30.0 % | N/A | PMID:24856302 |

## 4. PK Reachability & Safety Assessment
Preclinical substituted 3-anilino-quinolin-2(1H)-one from a PDK1 SAR series (PMID:24856302; weak 30.0% PDK1 inhibition). No human clinical trials (ClinicalTrials.gov: 0), no FDA drug label (OpenFDA: 0), and no human or preclinical PK parameters (Cmax, AUC, t1/2, %F, fu) are reported in ChEMBL or EuropePMC. Physicochemical profile is Ro5-compliant (0 violations, MW 373.42, ALogP 3.77, TPSA 101.02 A^2, QED 0.6503) with 0 PAINS/Brenk/ChEMBL structural alerts, suggesting plausible oral/cellular permeability in principle, but free systemic exposure at a 15-PGDH-relevant concentration remains completely unestablished.