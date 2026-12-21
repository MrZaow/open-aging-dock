<!-- task_key=pk_cmax_audit:maob_CHEMBL118660 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

### PK & Exposure Audit: `maob_CHEMBL118660` (CHEMBL118660)
- **Target**: `maob` | **Source / Phase**: ChEMBL37 · MacBook-Air-de-Robin (Catalog) | **Verdict**: **`PK_SAFETY_BLOCK`**
- **InChIKey**: `YNDPBCATUFBWKN-UHFFFAOYSA-N`

#### 1. Human Clinical PK & Regulatory Coverage (Live HTTP)
- **ClinicalTrials.gov v2**: 0 trials found (`NCT`: none).
- **OpenFDA (Label / FAERS)**: 0 label / 0 event records (HTTP 404).
- **EuropePMC (exact ID / InChIKey)**: 0 indexed publications for this exact structure.
- **Human PK Parameters**: **0 human PK data** (`Cmax = N/A`, `fu = N/A`, `%F = N/A`, `t1/2 = N/A`, `AUC = N/A`).

#### 2. RDKit Physicochemical & Structural Alert Profile
- **MW**: `390.87` Da | **ALogP**: `5.19` | **TPSA**: `49.41` A2
- **HBD / HBA / RotB**: `1 / 2 / 3` | **Formal Charge**: `0`
- **Ro5 Violations**: `1` | **QED**: `0.669`
- **RDKit PAINS**: `0` | **RDKit Brenk**: `0` | **ChEMBL Structural Alerts**: `0`

#### 3. PubChem & ChEMBL Bioactivity Evidence
- **PubChem**: CID:2981363 | **ChEMBL**: CHEMBL118660
- `Vasopressin V1a receptor` (Rattus norvegicus): `IC50 = 1600.0 nM` (pChEMBL 5.80) [CHEMBL820170, doc `CHEMBL1129629`]
- `Vasopressin V2 receptor` (Rattus norvegicus): `IC50 = 420.0 nM` (pChEMBL 6.38) [CHEMBL818806, doc `CHEMBL1129629`]

#### 4. Exposure Assessment & Next Steps
Catalog compound `CHEMBL118660` (PubChem CID:2981363, tetrahydroquinoline bis-amide) triggers a **PK_SAFETY_BLOCK** due to verified potent sub-micromolar off-target activity in ChEMBL/PubChem (`CHEMBL1129629`, PMID:8784453): rat Vasopressin V2 receptor displacement IC50 = **420.0 nM** (pChEMBL 6.38, `Rattus norvegicus`, PubChem AID 217680) and rat Vasopressin V1a receptor IC50 = **1600.0 nM** (pChEMBL 5.80, PubChem AID 217226). Designed within an orally active aquaretic V2 antagonist series (PMID:8784453), 420 nM V2 blockade poses a direct off-target polyuria/aquaresis/electrolyte liability for chronic MAO-B dosing, compounded by 1 Ro5 violation (ALogP = 5.19; MW 390.87, TPSA 49.41 A2, QED 0.6690) and 0 human PK/trials.

**Recommendation**: Deprioritize or redesign ortho-benzoyl substituent to abolish human V2/V1a receptor antagonism (<10 uM) and lower ALogP below 5 before any in vivo MAO-B testing.