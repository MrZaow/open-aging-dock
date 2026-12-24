<!-- task_key=pk_cmax_audit:nlrp3_CHEMBL4434956 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

### PK & Exposure Audit: `nlrp3_CHEMBL4434956` (CHEMBL4434956)
- **Target**: `nlrp3` | **Source / Phase**: ChEMBL37 (Catalog) | **Verdict**: **`PK_SAFETY_BLOCK`**
- **InChIKey**: `OHEKMGYANKEYGO-UHFFFAOYSA-N` | **PubChem CID**: `155510649`

#### 1. Human Clinical PK & Regulatory Coverage (Live HTTP)
- **ClinicalTrials.gov v2**: 0 trials found.
- **OpenFDA (Label / FAERS)**: 0 label hits, 0 FAERS event hits.
- **EuropePMC (ID / InChIKey search)**: 0 direct hits (ChEMBL literature linked via curated document PMIDs/DOIs).
- **Human PK Parameters**: **0 human PK data** (`Cmax = N/A`, `fu = N/A`, `%F = N/A`, `t1/2 = N/A`, `AUC = N/A`).

#### 2. RDKit Physicochemical & Structural Alert Profile
- **MW**: `373.43` Da | **ALogP**: `3.83` | **TPSA**: `58.69` A2
- **HBD / HBA / RotB**: `1 / 3 / 3` | **Formal Charge**: `0`
- **Ro5 Violations**: `0` | **QED**: `0.7585`
- **RDKit PAINS**: `0` | **RDKit Brenk**: `0` | **ChEMBL Structural Alerts**: `MLSMR:Dye 11`

#### 3. ChEMBL & PubChem Bioactivity Evidence
  - `Beta-secretase 1` (`CHEMBL4822`, Homo sapiens): `Inhibition = 92.03 %` — Inhibition of human BACE1 (1 to 460 residues) expressed in baculovirus infected insect cells at 10 uM using Rh-EVNLDAEFK-quencher as substrate measured after 90 mins by FRET assay relative to control (PMID:31711785)
  - `Beta-secretase 1` (`CHEMBL4822`, Homo sapiens): `IC50 = 328.1 nM`, pChEMBL=6.48 — Inhibition of human BACE1 (1 to 460 residues) expressed in baculovirus infected insect cells using Rh-EVNLDAEFK-quencher as substrate measured after 90 mins by FRET assay (PMID:31711785)
  - `No relevant target` (`CHEMBL2362975`, N/A): `LogP = 2.35 ` — 1-Octanol/water distribution coefficient, logP of compound at 60 ug/ml shaken for 30 mins and measured by ultraviolet spectrophotometry analysis (PMID:31711785)

#### 4. Exposure Assessment & Next Steps
Preclinical 2-amino-imidazol-4-one (`CHEMBL4434956`, `CID:155510649`) from `PMID:31711785` (2019) with 0 human PK/trials. RDKit gives MW 373.43, ALogP 3.83, TPSA 58.69 A2, Ro5=0, QED 0.7585, 0 PAINS/Brenk alerts, while ChEMBL flags 1 `MLSMR: Dye 11` alert and records a measured octanol/water `LogP = 2.35` (`CHEMBL2362975`). Critically, ChEMBL documents potent sub-micromolar inhibition of human **Beta-secretase 1 (`BACE1`, `CHEMBL4822`)** (`IC50 = 328.1 nM`, `pChEMBL = 6.48`; `92.03%` inhibition at 10 uM). Chronic clinical BACE1 inhibition has repeatedly caused cognitive worsening and neuropsychiatric adverse events.

**Recommendation**: **Safety block** (`PK_SAFETY_BLOCK`) — potent human BACE1 off-target inhibition (328.1 nM) blocks advancement unless BACE1 activity is ablated (>10 uM) while preserving NLRP3 potency.