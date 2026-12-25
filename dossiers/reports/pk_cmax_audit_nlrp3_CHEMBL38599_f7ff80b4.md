<!-- task_key=pk_cmax_audit:nlrp3_CHEMBL38599 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

### PK & Exposure Audit: `nlrp3_CHEMBL38599` (`CHEMBL38599`)
- **Target**: `nlrp3` | **Source / Phase**: ChEMBL37 · MacBook-Air-de-Robin / Catalog | **Verdict**: **`PK_LOW_EXPOSURE`**
- **InChIKey**: `HTOJULRHARTVDL-UHFFFAOYSA-N` | **PubChem CID**: `44287575` | **ChEMBL `max_phase`**: `None` | **`pref_name`**: `None`

#### 1. Human Clinical PK & Regulatory Coverage (Live HTTP)
- **ClinicalTrials.gov v2**: 0 trials found (`NCT`: none).
- **OpenFDA (Label / FAERS)**: 0 records found (unregistered preclinical compound).
- **EuropePMC (ID / InChIKey search)**: 0 hits by ID/InChIKey; linked ChEMBL document PMIDs verified separately.
- **Human PK Parameters**: **0 human PK data** (`Cmax = N/A`, `fu = N/A`, `%F = N/A`, `t1/2 = N/A`).

#### 2. RDKit Physicochemical & Structural Alert Profile
- **MW**: `354.41` Da | **ALogP**: `4.87` | **TPSA**: `47.18` A2 | **HBD/HBA**: `0/3` | **RotB**: `1`
- **Ro5 Violations**: `0` | **QED**: `0.6264` | **Fsp3**: `0.174` | **Aromatic Rings**: `3`
- **PAINS**: 0 (none) | **Brenk**: 0 (none)

#### 3. Verified ChEMBL Bioactivities & ADME
  - `Cavia porcellus` (Cavia porcellus): `IC50 > 2000.0 nM` (CHEMBL1126379, no PMID) — Relaxant activity expressed as in vitro inhibition of tone in guinea pig trachealis
  - `Cavia porcellus` (Cavia porcellus): `Intrinsic activity = 0.21` (CHEMBL1126379, no PMID) — Inhibition of tone in guinea pig trachealis

#### 4. PK/Exposure & Safety Assessment
ChEMBL records only 2 guinea pig trachealis tone assays in CHEMBL1126379 (cromakalim pyrrole analog; IC50 > 2000.0 nM, intrinsic activity = 0.21). There are 0 human bioactivities, 0 clinical trials, 0 OpenFDA entries, 0 human PK parameters (Cmax, fu, %F, t1/2 N/A), and 0 RDKit PAINS/Brenk alerts (ALogP 4.87, RotB 1, HBD 0).
