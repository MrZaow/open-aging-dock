<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL21512 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

### PK & Exposure Audit: `15pgdh_CHEMBL21512` (`CHEMBL21512`)
- **Target**: `15pgdh` | **Source / Phase**: ChEMBL37 / Catalog | **Verdict**: **`PK_LOW_EXPOSURE`**
- **InChIKey**: `HCFFKRYCYIANDO-JXMROGBWSA-N` | **PubChem CID**: `44274607` | **ChEMBL `max_phase`**: `None` | **`pref_name`**: `None`

#### 1. Human Clinical PK & Regulatory Coverage (Live HTTP)
- **ClinicalTrials.gov v2**: 0 trials found (`NCT`: none).
- **OpenFDA (Label / FAERS)**: 0 records found (unregistered preclinical compound).
- **EuropePMC (ID / InChIKey search)**: 0 hits by ID/InChIKey; linked ChEMBL document PMIDs verified separately.
- **Human PK Parameters**: **0 human PK data** (`Cmax = N/A`, `fu = N/A`, `%F = N/A`, `t1/2 = N/A`).

#### 2. RDKit Physicochemical & Structural Alert Profile
- **MW**: `322.43` Da | **ALogP**: `4.47` | **TPSA**: `34.14` A2 | **HBD/HBA**: `0/2` | **RotB**: `5`
- **Ro5 Violations**: `0` | **QED**: `0.6944` | **Fsp3**: `0.1` | **Aromatic Rings**: `3`
- **PAINS**: 0 (none) | **Brenk**: 0 (none)

#### 3. Verified ChEMBL Bioactivities & ADME
  - `Trichophyton benhamiae` (Trichophyton benhamiae): `MIC > 100.0 ug.mL-1` (CHEMBL1123199, PMID:3510297) — Antifungal activity measured against Trichophyton mentagrophytes
  - `Epidermophyton floccosum` (Epidermophyton floccosum): `MIC > 100.0 ug.mL-1` (CHEMBL1123199, PMID:3510297) — Antifungal activity against Epidermophyton floccosum.
  - `Microsporum canis` (Microsporum canis): `MIC > 100.0 ug.mL-1` (CHEMBL1123199, PMID:3510297) — Antifungal activity against Microsporum canis
  - `Aspergillus fumigatus` (Aspergillus fumigatus): `MIC > 100.0 ug.mL-1` (CHEMBL1123199, PMID:3510297) — Antifungal activity measured against Aspergillus fumigatus
  - `Sporothrix schenckii` (Sporothrix schenckii): `MIC > 100.0 ug.mL-1` (CHEMBL1123199, PMID:3510297) — Antifungal activity measured against Sporothrix schenck ii.
  - `Candida parapsilosis` (Candida parapsilosis): `MIC > 100.0 ug.mL-1` (CHEMBL1123199, PMID:3510297) — Antifungal activity against Candida parapsilosis.

#### 4. PK/Exposure & Safety Assessment
All 6 ChEMBL bioactivities (CHEMBL1123199, PMID:3510297) are inactive antifungal MIC > 100.0 ug.mL-1 across Trichophyton benhamiae, Epidermophyton floccosum, Microsporum canis, Aspergillus fumigatus, Sporothrix schenckii, and Candida parapsilosis. No human enzyme/receptor, hERG, cytotoxicity, or PK parameters exist (Cmax, fu, %F, t1/2 all N/A), and RDKit flags 0 PAINS/Brenk alerts (TPSA 34.14 A2, ALogP 4.47, HBD 0).
