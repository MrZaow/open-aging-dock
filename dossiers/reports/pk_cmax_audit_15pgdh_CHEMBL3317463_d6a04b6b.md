<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL3317463 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Cmax Audit: 15pgdh_CHEMBL3317463 (CHEMBL3317463)

**Verdict:** `PK_SAFETY_BLOCK`

## 1. Identity & Clinical / Regulatory Status
- **ChEMBL:** `CHEMBL3317463` (`pref_name`: None, `max_phase`: None, `oral`: False)
- **PubChem:** CID 118709028 (InChIKey `JLSIXMHCGVJRFX-UHFFFAOYSA-N`, formula `C18H14N4O`)
- **ClinicalTrials.gov v2:** 0 studies found
- **OpenFDA Drug Labels:** 0 records (HTTP 404)
- **EuropePMC (ID/InChIKey queries):** 0 / 0 hits
- **Human PK Parameters:** Cmax = none (0), fu = none (0), oral %F = none (0), t1/2 = none (0)

## 2. RDKit Physicochemical & Structural Alert Profile
- **MW:** 302.34 Da | **ALogP:** 3.18 | **TPSA:** 70.71 A2
- **HBD:** 1 | **HBA:** 3 | **RotB:** 3 | **Ro5 violations:** 0 | **QED:** 0.8074
- **Alerts:** PAINS: none (count=0); BRENK: none (count=0)

## 3. Verified ChEMBL Bioactivities (2 records)
- `CHEMBL2362975` (No relevant target): Retention_time = 3.897 min [CHEMBL3352336, PMID:25037918] — Retention time of the compound
- `CHEMBL612545` (Unchecked): Ki > 5000.0 nM [CHEMBL4316626, PMID:30879861] — Inhibition of recombinant rat FAAH deltaTM mutant expressed in Escherichia coli using 14C-labeled oleamide as substrate preincubated for ...

## 4. PK Reachability & Safety Assessment
Preclinical catalog N-acyl pyrazole urea (C4-cyano substituted) with 0 human trials, 0 OpenFDA labels, and 0 human PK/Cmax/fu/%F data. Although RDKit PAINS=0 and BRENK=0 and rat FAAH inhibition was weak (Ki > 5000.0 nM, CHEMBL612545, CHEMBL4316626, PMID:30879861), PMID:30879861 explicitly documents that N-acyl pyrazoles are active-site acylating (irreversible covalent) serine hydrolase inhibitors whose reactivity is maximized by electron-withdrawing C4-CN pyrazole substitution (CN > H > Me). This reactive acylating warhead without broad serine-hydrolase selectivity or human PK triggers PK_SAFETY_BLOCK.
