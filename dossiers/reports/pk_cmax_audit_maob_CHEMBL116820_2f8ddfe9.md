<!-- task_key=pk_cmax_audit:maob_CHEMBL116820 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

### PK & Exposure Audit: `maob_CHEMBL116820` (CHEMBL116820)
- **Target**: `maob` | **Source / Phase**: ChEMBL37 · MacBook-Air-de-Robin (Catalog) | **Verdict**: **`PK_LOW_EXPOSURE`**
- **InChIKey**: `OLQZWHBUNRDXBR-UHFFFAOYSA-N`

#### 1. Human Clinical PK & Regulatory Coverage (Live HTTP)
- **ClinicalTrials.gov v2**: 0 trials found (`NCT`: none).
- **OpenFDA (Label / FAERS)**: 0 label / 0 event records (HTTP 404).
- **EuropePMC (exact ID / InChIKey)**: 0 indexed publications for this exact structure.
- **Human PK Parameters**: **0 human PK data** (`Cmax = N/A`, `fu = N/A`, `%F = N/A`, `t1/2 = N/A`, `AUC = N/A`).

#### 2. RDKit Physicochemical & Structural Alert Profile
- **MW**: `372.42` Da | **ALogP**: `4.29` | **TPSA**: `58.64` A2
- **HBD / HBA / RotB**: `1 / 3 / 3` | **Formal Charge**: `0`
- **Ro5 Violations**: `0` | **QED**: `0.7462`
- **RDKit PAINS**: `0` | **RDKit Brenk**: `0` | **ChEMBL Structural Alerts**: `0`

#### 3. PubChem & ChEMBL Bioactivity Evidence
- **PubChem**: CID:10595449 | **ChEMBL**: CHEMBL116820
- `Vasopressin V1a receptor` (Rattus norvegicus): `IC50 = 7700.0 nM` (pChEMBL 5.11) [CHEMBL820170, doc `CHEMBL1129629`]
- `Vasopressin V2 receptor` (Rattus norvegicus): `IC50 = 4100.0 nM` (pChEMBL 5.39) [CHEMBL818806, doc `CHEMBL1129629`]

#### 4. Exposure Assessment & Next Steps
Catalog compound `CHEMBL116820` (PubChem CID:10595449, benzoxazine bis-amide). RDKit shows 0 Ro5 violations (MW 372.42, ALogP 4.29, TPSA 58.64 A2, HBD 1, HBA 3, RotB 3, QED 0.7462), 0 PAINS, 0 Brenk, and 0 ChEMBL structural alerts. ChEMBL (`CHEMBL1129629`, PMID:8784453; PubChem AIDs 217226/217680) records weak micromolar off-target binding at rat Vasopressin V2 receptor (IC50 = 4100.0 nM / 4.1 uM, pChEMBL 5.39) and rat Vasopressin V1a receptor (IC50 = 7700.0 nM / 7.7 uM, pChEMBL 5.11)—~10-fold weaker than `CHEMBL118660`—with 0 human clinical trials and 0 human PK/Cmax/fu/%F.

**Recommendation**: Confirm human MAO-B/MAO-A selectivity and counterscreen human V2/V1a receptors alongside microsomal CLint, plasma fu, and brain Kp,uu.