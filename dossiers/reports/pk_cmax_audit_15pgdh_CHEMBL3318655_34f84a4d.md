<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL3318655 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

### PK & Exposure Audit: `15pgdh_CHEMBL3318655` (`CHEMBL3318655`)
- **Target**: `15pgdh` | **Source / Phase**: ChEMBL37 · MacBook-Air-de-Robin / Catalog | **Verdict**: **`PK_SAFETY_BLOCK`**
- **InChIKey**: `LTOQEYXHWLHJPU-UHFFFAOYSA-N` | **PubChem CID**: `118709031` | **ChEMBL `max_phase`**: `None` | **`pref_name`**: `None`

#### 1. Human Clinical PK & Regulatory Coverage (Live HTTP)
- **ClinicalTrials.gov v2**: 0 trials found (`NCT`: none).
- **OpenFDA (Label / FAERS)**: 0 records found (unregistered preclinical compound).
- **EuropePMC (ID / InChIKey search)**: 0 hits by ID/InChIKey; linked ChEMBL document PMIDs verified separately.
- **Human PK Parameters**: **0 human PK data** (`Cmax = N/A`, `fu = N/A`, `%F = N/A`, `t1/2 = N/A`).

#### 2. RDKit Physicochemical & Structural Alert Profile
- **MW**: `303.32` Da | **ALogP**: `3.61` | **TPSA**: `67.91` A2 | **HBD/HBA**: `0/4` | **RotB**: `3`
- **Ro5 Violations**: `0` | **QED**: `0.741` | **Fsp3**: `0.056` | **Aromatic Rings**: `3`
- **PAINS**: 0 (none) | **Brenk**: 0 (none)

#### 3. Verified ChEMBL Bioactivities & ADME
  - `No relevant target` (N/A): `Retention_time = 4.103 min` (CHEMBL3352336, PMID:25037918) — Retention time of the compound
  - `Unchecked` (N/A): `Ki > 5000.0 nM` (CHEMBL4316626, PMID:30879861) — Inhibition of recombinant rat FAAH deltaTM mutant expressed in Escherichia coli using 14C-labeled oleamide as substrate preincubated for 3 hrs followed by substrate addition and measured by TLC based Dixon-plot analysis

#### 4. PK/Exposure & Safety Assessment
Although RDKit PAINS/Brenk are 0 and rat FAAH inhibition is weak (Ki > 5000.0 nM in CHEMBL4316626, PMID:30879861; HPLC retention time 4.103 min in CHEMBL3352336, PMID:25037918), PMID:30879861 explicitly demonstrates that N-acyl pyrazole carbamates with a C4-CN leaving group (CN > H > Me) function as reactive active-site acylating covalent warheads targeting serine hydrolases, creating an unprofiled covalent reactivity hazard in addition to 0 human PK data.
