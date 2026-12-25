<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL123987 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

### PK & Exposure Audit: `15pgdh_CHEMBL123987` (`CHEMBL123987`)
- **Target**: `15pgdh` | **Source / Phase**: ChEMBL37 · MacBook-Air-de-Robin / Catalog | **Verdict**: **`PK_SAFETY_BLOCK`**
- **InChIKey**: `FLKKEIPZPPWUDF-UHFFFAOYSA-N` | **PubChem CID**: `11824245` | **ChEMBL `max_phase`**: `None` | **`pref_name`**: `None`

#### 1. Human Clinical PK & Regulatory Coverage (Live HTTP)
- **ClinicalTrials.gov v2**: 0 trials found (`NCT`: none).
- **OpenFDA (Label / FAERS)**: 0 records found (unregistered preclinical compound).
- **EuropePMC (ID / InChIKey search)**: 0 hits by ID/InChIKey; linked ChEMBL document PMIDs verified separately.
- **Human PK Parameters**: **0 human PK data** (`Cmax = N/A`, `fu = N/A`, `%F = N/A`, `t1/2 = N/A`).

#### 2. RDKit Physicochemical & Structural Alert Profile
- **MW**: `348.45` Da | **ALogP**: `2.29` | **TPSA**: `59.37` A2 | **HBD/HBA**: `1/4` | **RotB**: `5`
- **Ro5 Violations**: `0` | **QED**: `0.8425` | **Fsp3**: `0.333` | **Aromatic Rings**: `2`
- **PAINS**: 0 (none) | **Brenk**: cyanamide

#### 3. Verified ChEMBL Bioactivities & ADME
  - `Cathepsin K` (Homo sapiens): `IC50 > 10000.0 nM` (CHEMBL1145055, PMID:12904076) — In vitro inhibitory activity against human cathepsin K, using 2 uM of Z -Leu-Arg-AMC as substrate
  - `Procathepsin L` (Homo sapiens): `IC50 > 10000.0 nM` (CHEMBL1145055, PMID:12904076) — In vitro inhibitory activity against human cathepsin L, using 2 uM of Z -Leu-Arg-AMC as substrate
  - `Cathepsin S` (Homo sapiens): `IC50 > 10000.0 nM` (CHEMBL1145055, PMID:12904076) — In vitro inhibitory activity against human cathepsin S, using 2 uM of Z -Leu-Arg-AMC as substrate
  - `Cathepsin B` (Homo sapiens): `IC50 > 10000.0 nM` (CHEMBL1145055, PMID:12904076) — In vitro inhibitory activity against human cathepsin B, using 2 uM of Z -Leu-Arg-AMC as substrate

#### 4. PK/Exposure & Safety Assessment
RDKit structural filtering detects a Brenk reactive alert (`cyanamide`) corresponding to the N-(cyanomethyl)acetamide (aminoacetonitrile) reversible covalent cysteine-protease warhead. Although ChEMBL (CHEMBL1145055, PMID:12904076) records IC50 > 10000.0 nM against human cathepsins K, L, S, and B, the electrophilic nitrile warhead remains an unmitigated covalent reactivity liability across untested nucleophilic/protease sites alongside 0 human PK data.
