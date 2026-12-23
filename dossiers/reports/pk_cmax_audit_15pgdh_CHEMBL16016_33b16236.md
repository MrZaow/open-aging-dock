<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL16016 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Cmax Audit: 15pgdh_CHEMBL16016 (CHEMBL16016)

**Verdict:** `PK_SAFETY_BLOCK`

## 1. Identity & Clinical / Regulatory Status
- **ChEMBL:** `CHEMBL16016` (`pref_name`: None, `max_phase`: None, `oral`: False)
- **PubChem:** CID 13615447 (InChIKey `LSPFEPQGLUNUKX-UHFFFAOYSA-N`, formula `C16H11ClO2`)
- **ClinicalTrials.gov v2:** 0 studies found
- **OpenFDA Drug Labels:** 0 records (HTTP 404)
- **EuropePMC (ID/InChIKey queries):** 0 / 0 hits
- **Human PK Parameters:** Cmax = none (0), fu = none (0), oral %F = none (0), t1/2 = none (0)

## 2. RDKit Physicochemical & Structural Alert Profile
- **MW:** 270.72 Da | **ALogP:** 4.04 | **TPSA:** 30.21 A2
- **HBD:** 0 | **HBA:** 2 | **RotB:** 2 | **Ro5 violations:** 0 | **QED:** 0.7035
- **Alerts:** PAINS: none (count=0); BRENK: none (count=0)

## 3. Verified ChEMBL Bioactivities (2 records)
- `CHEMBL2386` (Chymotrypsin-C): Ki = 63000.0 nM, pChEMBL=4.20 [CHEMBL1123301, PMID:3806568] — In vitro binding affinity towards alpha-chymotrypsin from bovine pancreas.
- `CHEMBL2386` (Chymotrypsin-C): kinact = 0.047 min-1 [CHEMBL1123301, PMID:3806568] — Maximum rate of inactivation towards alpha-chymotrypsin calculated as the inactivation rate constant (Kinact)

## 4. PK Reachability & Safety Assessment
Preclinical catalog 6-chloro-2-pyranone derivative with 0 human trials, 0 OpenFDA labels, and 0 human PK/Cmax/fu/%F. Although RDKit PAINS=0 and BRENK=0, ChEMBL and literature (CHEMBL1123301, PMID:3806568) directly verify covalent enzyme inactivation of Chymotrypsin-C / alpha-chymotrypsin (CHEMBL2386, Ki = 63000.0 nM, pChEMBL=4.20; kinact = 0.047 min-1). PMID:3806568 establishes that 6-chloro-2-pyranones act as irreversible electrophilic inactivators (fastest among 6-halopyrones), presenting a verified covalent/reactive liability (PK_SAFETY_BLOCK).
