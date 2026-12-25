<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL115074 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

### PK & Exposure Audit: `15pgdh_CHEMBL115074` (`CHEMBL115074`)
- **Target**: `15pgdh` | **Source / Phase**: ChEMBL37 · MacBook-Air-de-Robin / Catalog | **Verdict**: **`PK_SAFETY_BLOCK`**
- **InChIKey**: `OTLDISKCVLOYGZ-UHFFFAOYSA-N` | **PubChem CID**: `9905882` | **ChEMBL `max_phase`**: `None` | **`pref_name`**: `None`

#### 1. Human Clinical PK & Regulatory Coverage (Live HTTP)
- **ClinicalTrials.gov v2**: 0 trials found (`NCT`: none).
- **OpenFDA (Label / FAERS)**: 0 records found (unregistered preclinical compound).
- **EuropePMC (ID / InChIKey search)**: 0 hits by ID/InChIKey; linked ChEMBL document PMIDs verified separately.
- **Human PK Parameters**: **0 human PK data** (`Cmax = N/A`, `fu = N/A`, `%F = N/A`, `t1/2 = N/A`).

#### 2. RDKit Physicochemical & Structural Alert Profile
- **MW**: `338.45` Da | **ALogP**: `2.85` | **TPSA**: `55.56` A2 | **HBD/HBA**: `1/3` | **RotB**: `7`
- **Ro5 Violations**: `0` | **QED**: `0.8445` | **Fsp3**: `0.381` | **Aromatic Rings**: `2`
- **PAINS**: 0 (none) | **Brenk**: 0 (none)

#### 3. Verified ChEMBL Bioactivities & ADME
  - `Leukotriene A-4 hydrolase` (Homo sapiens): `IC50 = 130.0 nM` (CHEMBL1134981, PMID:12419366) — Inhibition of leukotriene A4 hydrolase in human recombinant assay
  - `Homo sapiens` (Homo sapiens): `IC50 = 640.0 nM` (CHEMBL1134981, PMID:12419366) — Inhibition of leukotriene B4 production in human whole blood
  - `Mus musculus` (Mus musculus): `Inhibition = 95.0 %` (CHEMBL1134981, PMID:12419366) — Ex vivo inhibition of LTB4 production in mouse whole blood at 10 mg/kg
  - `Mus musculus` (Mus musculus): `ED90 = 3.0 mg kg-1` (CHEMBL1134981, PMID:12419366) — Oral potency for Ex vivo inhibition of LTB4 production in mouse whole blood

#### 4. PK/Exposure & Safety Assessment
Although RDKit properties are favorable (MW 338.45, ALogP 2.85, TPSA 55.56 A2, HBD 1, HBA 3, RotB 7, Ro5=0, QED 0.8445, 0 PAINS/Brenk), ChEMBL (CHEMBL1134981, PMID:12419366) documents potent off-target inhibition of human leukotriene A-4 hydrolase (IC50 = 130.0 nM), confirmed in human whole blood (LTB4 IC50 = 640.0 nM) and orally in mice (ED90 = 3.0 mg kg-1; 95.0% ex vivo inhibition at 10 mg/kg). This nanomolar human eicosanoid off-target activity and systemic LTB4 suppression pose a safety and pharmacodynamic confounding block for 15-PGDH evaluation.
