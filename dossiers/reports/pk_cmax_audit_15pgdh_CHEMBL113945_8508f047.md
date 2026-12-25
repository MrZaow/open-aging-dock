<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL113945 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

### PK & Exposure Audit: `15pgdh_CHEMBL113945` (`CHEMBL113945`)
- **Target**: `15pgdh` | **Source / Phase**: ChEMBL37 · MacBook-Air-de-Robin / Catalog | **Verdict**: **`PK_SAFETY_BLOCK`**
- **InChIKey**: `URXCYPVNQXEDPU-UHFFFAOYSA-N` | **PubChem CID**: `44342693` | **ChEMBL `max_phase`**: `None` | **`pref_name`**: `None`

#### 1. Human Clinical PK & Regulatory Coverage (Live HTTP)
- **ClinicalTrials.gov v2**: 0 trials found (`NCT`: none).
- **OpenFDA (Label / FAERS)**: 0 records found (unregistered preclinical compound).
- **EuropePMC (ID / InChIKey search)**: 0 hits by ID/InChIKey; linked ChEMBL document PMIDs verified separately.
- **Human PK Parameters**: **0 human PK data** (`Cmax = N/A`, `fu = N/A`, `%F = N/A`, `t1/2 = N/A`).

#### 2. RDKit Physicochemical & Structural Alert Profile
- **MW**: `346.3` Da | **ALogP**: `5.04` | **TPSA**: `39.44` A2 | **HBD/HBA**: `0/3` | **RotB**: `4`
- **Ro5 Violations**: `1` | **QED**: `0.6212` | **Fsp3**: `0.105` | **Aromatic Rings**: `3`
- **PAINS**: 0 (none) | **Brenk**: isolated_alkene

#### 3. Verified ChEMBL Bioactivities & ADME
  - `SGC-7901` (Homo sapiens): `IC50 = 5260.0 nM` (CHEMBL1136278, PMID:14505641) — In vitro anti-cancer activity against SGC-7901 cell

#### 4. PK/Exposure & Safety Assessment
ChEMBL (CHEMBL1136278, PMID:14505641) documents in vitro cytotoxicity against human gastric adenocarcinoma SGC-7901 cells (IC50 = 5260.0 nM). In addition, RDKit flags both a Brenk structural alert (`isolated_alkene` on the allyl aryl ether moiety) and a Lipinski violation (Ro5=1, ALogP 5.04 > 5), with 0 human PK parameters.
