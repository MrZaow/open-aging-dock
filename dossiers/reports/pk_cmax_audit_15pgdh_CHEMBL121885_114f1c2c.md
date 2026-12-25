<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL121885 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

### PK & Exposure Audit: `15pgdh_CHEMBL121885` (`CHEMBL121885`)
- **Target**: `15pgdh` | **Source / Phase**: ChEMBL37 · MacBook-Air-de-Robin / Catalog | **Verdict**: **`PK_LOW_EXPOSURE`**
- **InChIKey**: `ZUDFSSWEJQXWDE-UHFFFAOYSA-N` | **PubChem CID**: `11301624` | **ChEMBL `max_phase`**: `None` | **`pref_name`**: `None`

#### 1. Human Clinical PK & Regulatory Coverage (Live HTTP)
- **ClinicalTrials.gov v2**: 0 trials found (`NCT`: none).
- **OpenFDA (Label / FAERS)**: 0 records found (unregistered preclinical compound).
- **EuropePMC (ID / InChIKey search)**: 0 hits by ID/InChIKey; linked ChEMBL document PMIDs verified separately.
- **Human PK Parameters**: **0 human PK data** (`Cmax = N/A`, `fu = N/A`, `%F = N/A`, `t1/2 = N/A`).

#### 2. RDKit Physicochemical & Structural Alert Profile
- **MW**: `319.41` Da | **ALogP**: `4.34` | **TPSA**: `49.94` A2 | **HBD/HBA**: `2/3` | **RotB**: `4`
- **Ro5 Violations**: `0` | **QED**: `0.752` | **Fsp3**: `0.25` | **Aromatic Rings**: `3`
- **PAINS**: 0 (none) | **Brenk**: 0 (none)

#### 3. Verified ChEMBL Bioactivities & ADME
  - `Staphylococcus aureus` (Staphylococcus aureus): `MIC = 64.0 ug.mL-1` (CHEMBL1148360, PMID:15214796) — Antibacterial activity against Staphylococcus aureus FDA 209P
  - `Staphylococcus aureus` (Staphylococcus aureus): `MIC = 64.0 ug.mL-1` (CHEMBL1148360, PMID:15214796) — Antibacterial activity against Staphylococcus aureus KMP9 (MRSA)
  - `Escherichia coli` (Escherichia coli): `MIC = 128.0 ug.mL-1` (CHEMBL1148360, PMID:15214796) — Antibacterial activity against Escherichia coli NIHJ JC-2
  - `Escherichia coli` (Escherichia coli): `MIC = 64.0 ug.mL-1` (CHEMBL1148360, PMID:15214796) — Antibacterial activity against Escherichia coli K 901

#### 4. PK/Exposure & Safety Assessment
ChEMBL records 4 weak antibacterial MIC measurements in CHEMBL1148360 (PMID:15214796): 64.0 ug.mL-1 against S. aureus FDA 209P, S. aureus MRSA KMP9, and E. coli K 901, and 128.0 ug.mL-1 against E. coli NIHJ JC-2. No human target, cytotoxicity, hERG, ADME, or PK data exist (Cmax, fu, %F, t1/2 N/A), and RDKit shows 0 PAINS/Brenk alerts.
