<!-- task_key=pk_cmax_audit:nlrp3_CHEMBL115061 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

### PK & Exposure Audit: `nlrp3_CHEMBL115061` (`CHEMBL115061`)
- **Target**: `nlrp3` | **Source / Phase**: ChEMBL37 · MacBook-Air-de-Robin / Catalog | **Verdict**: **`PK_LOW_EXPOSURE`**
- **InChIKey**: `YRMYNVOBRVWOJS-UHFFFAOYSA-N` | **PubChem CID**: `10340040` | **ChEMBL `max_phase`**: `None` | **`pref_name`**: `None`

#### 1. Human Clinical PK & Regulatory Coverage (Live HTTP)
- **ClinicalTrials.gov v2**: 0 trials found (`NCT`: none).
- **OpenFDA (Label / FAERS)**: 0 records found (unregistered preclinical compound).
- **EuropePMC (ID / InChIKey search)**: 0 hits by ID/InChIKey; linked ChEMBL document PMIDs verified separately.
- **Human PK Parameters**: **0 human PK data** (`Cmax = N/A`, `fu = N/A`, `%F = N/A`, `t1/2 = N/A`).

#### 2. RDKit Physicochemical & Structural Alert Profile
- **MW**: `385.39` Da | **ALogP**: `5.43` | **TPSA**: `50.19` A2 | **HBD/HBA**: `1/3` | **RotB**: `2`
- **Ro5 Violations**: `1` | **QED**: `0.6396` | **Fsp3**: `0.273` | **Aromatic Rings**: `3`
- **PAINS**: 0 (none) | **Brenk**: 0 (none)

#### 3. Verified ChEMBL Bioactivities & ADME
  - `Plasmodium berghei` (Plasmodium berghei): `Delta mean survival time = 0.2` (CHEMBL1126276, PMID:1404226) — Antimalarial activity Plasmodium berghei infected mice (Mus musculus) after 640 mg/kg subcutaneous dose
  - `Plasmodium berghei` (Plasmodium berghei): `Delta mean survival time = 0.4` (CHEMBL1126276, PMID:1404226) — Antimalarial activity in Plasmodium berghei infected mice (Mus musculus) after 160 mg/kg subcutaneous dose
  - `Plasmodium berghei` (Plasmodium berghei): `Delta mean survival time = 0.0` (CHEMBL1126276, PMID:1404226) — Antimalarial activity in Plasmodium berghei infected mice (Mus musculus) after 40 mg/kg subcutaneous dose

#### 4. PK/Exposure & Safety Assessment
ChEMBL (CHEMBL1126276, PMID:1404226) records only 3 in vivo Plasmodium berghei mouse assays where subcutaneous doses of 40, 160, and 640 mg/kg yielded delta mean survival times of 0.0, 0.4, and 0.2 days (inactive). There are 0 human bioactivities, 0 clinical trials, 0 OpenFDA records, 0 human PK parameters, and 0 RDKit PAINS/Brenk alerts, though lipophilicity exceeds Lipinski's threshold (ALogP 5.43, Ro5=1).
