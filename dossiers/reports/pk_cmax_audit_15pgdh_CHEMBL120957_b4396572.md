<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL120957 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

### PK & Exposure Audit: `15pgdh_CHEMBL120957` (CHEMBL120957)
- **Target**: `15pgdh` | **Source / Phase**: ChEMBL37 · MacBook-Air-de-Robin (Catalog) | **Verdict**: **`PK_LOW_EXPOSURE`**
- **InChIKey**: `YSUZANLXQIVPEN-UHFFFAOYSA-N` | **PubChem CID**: `44346023`

#### 1. Human Clinical PK & Regulatory Coverage (Live HTTP)
- **ClinicalTrials.gov v2**: 0 trials found.
- **OpenFDA (Label / FAERS)**: 0 label hits, 0 FAERS event hits.
- **EuropePMC (ID / InChIKey search)**: 0 direct hits (ChEMBL literature linked via curated document PMIDs/DOIs).
- **Human PK Parameters**: **0 human PK data** (`Cmax = N/A`, `fu = N/A`, `%F = N/A`, `t1/2 = N/A`, `AUC = N/A`).

#### 2. RDKit Physicochemical & Structural Alert Profile
- **MW**: `406.61` Da | **ALogP**: `5.67` | **TPSA**: `32.34` A2
- **HBD / HBA / RotB**: `1 / 2 / 7` | **Formal Charge**: `0`
- **Ro5 Violations**: `1` | **QED**: `0.6425`
- **RDKit PAINS**: `0` | **RDKit Brenk**: `0` | **ChEMBL Structural Alerts**: `0`

#### 3. ChEMBL & PubChem Bioactivity Evidence
  - `C-C chemokine receptor type 3` (`CHEMBL3473`, Homo sapiens): `IC50 = 7800.0 nM`, pChEMBL=5.11 — Binding affinity was determined towards C-C chemokine receptor type 3 using [125I]-labeled eotaxin as radioligand (PMID:14505678)

#### 4. Exposure Assessment & Next Steps
Preclinical N-benzylpiperidine benzamide (`CHEMBL120957`, `CID:44346023`) from `PMID:14505678` (2003) with 0 human PK/trials. RDKit flags **1 Lipinski Ro5 violation** due to high lipophilicity (`ALogP = 5.67 > 5`; MW 406.61, TPSA 32.34 A2, HBD 1, HBA 2, RotB 7, QED 0.6425; 0 PAINS/Brenk/ChEMBL alerts). Combined with a basic tertiary piperidine amine, high lipophilicity and low TPSA suggest cationic amphiphilic behavior, high nonspecific tissue/plasma protein binding (very low fu), and CYP/hERG risk. Its only ChEMBL bioactivity is weak human CCR3 binding (`IC50 = 7800.0 nM`, `pChEMBL = 5.11`), with zero 15-PGDH, AChE, hERG, or human PK data.

**Recommendation**: Measure kinetic solubility, plasma fu, hERG/AChE counter-screens, and human 15-PGDH IC50; reduce ALogP (<4) before in vivo PK.