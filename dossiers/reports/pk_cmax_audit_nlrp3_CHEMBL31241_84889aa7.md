<!-- task_key=pk_cmax_audit:nlrp3_CHEMBL31241 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

### PK & Exposure Audit: `nlrp3_CHEMBL31241` (CHEMBL31241)
- **Target**: `nlrp3` | **Source / Phase**: ChEMBL37 (Catalog) | **Verdict**: **`PK_SAFETY_BLOCK`**
- **InChIKey**: `NSUSTNSFASZPEW-UHFFFAOYSA-N` | **PubChem CID**: `44278929`

#### 1. Human Clinical PK & Regulatory Coverage (Live HTTP)
- **ClinicalTrials.gov v2**: 0 trials found.
- **OpenFDA (Label / FAERS)**: 0 label hits, 0 FAERS event hits.
- **EuropePMC (ID / InChIKey search)**: 0 direct hits (ChEMBL literature linked via curated document PMIDs/DOIs).
- **Human PK Parameters**: **0 human PK data** (`Cmax = N/A`, `fu = N/A`, `%F = N/A`, `t1/2 = N/A`, `AUC = N/A`).

#### 2. RDKit Physicochemical & Structural Alert Profile
- **MW**: `375.43` Da | **ALogP**: `3.93` | **TPSA**: `65.64` A2
- **HBD / HBA / RotB**: `1 / 3 / 2` | **Formal Charge**: `0`
- **Ro5 Violations**: `0` | **QED**: `0.738`
- **RDKit PAINS**: `0` | **RDKit Brenk**: `0` | **ChEMBL Structural Alerts**: `0`

#### 3. ChEMBL & PubChem Bioactivity Evidence
  - `Oxytocin receptor` (`CHEMBL2049`, Homo sapiens): `Ki = 199.53 nM`, pChEMBL=6.70 — Ability to displace [3H]oxytocin from human OT receptor (hOT) (PMID:11992786)

#### 4. Exposure Assessment & Next Steps
Preclinical indole-piperidine benzoxazinone (`CHEMBL31241`, `CID:44278929`) from `PMID:11992786` (2002) with 0 human PK/trials. RDKit descriptors are clean (MW 375.43, ALogP 3.93, TPSA 65.64 A2, HBD 1, HBA 3, RotB 2, Ro5=0, QED 0.7380; 0 PAINS/Brenk/ChEMBL alerts), but ChEMBL documents potent sub-micromolar antagonism at the **human Oxytocin receptor (`CHEMBL2049`)** (`[3H]oxytocin` displacement `Ki = 199.53 nM`, `pChEMBL = 6.70`). Sub-200 nM human GPCR antagonism poses endocrine/reproductive and behavioral off-target hazards without any NLRP3 validation or human PK data.

**Recommendation**: **Safety block** (`PK_SAFETY_BLOCK`) — do not advance unless SAR separates NLRP3 activity from the 199.5 nM human Oxytocin receptor pharmacophore.