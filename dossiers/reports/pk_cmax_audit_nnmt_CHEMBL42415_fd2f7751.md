<!-- task_key=pk_cmax_audit:nnmt_CHEMBL42415 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

### PK & Exposure Audit: `nnmt_CHEMBL42415` (CHEMBL42415)
- **Target**: `nnmt` | **Source / Phase**: ChEMBL37 · MacBook-Air-de-Robin (Catalog) | **Verdict**: **`PK_SAFETY_BLOCK`**
- **InChIKey**: `UVIJBMMICWJDAD-UHFFFAOYSA-N` | **PubChem CID**: `44289108`

#### 1. Human Clinical PK & Regulatory Coverage (Live HTTP)
- **ClinicalTrials.gov v2**: 0 trials found.
- **OpenFDA (Label / FAERS)**: 0 label hits, 0 FAERS event hits.
- **EuropePMC (ID / InChIKey search)**: 0 direct hits (ChEMBL literature linked via curated document PMIDs/DOIs).
- **Human PK Parameters**: **0 human PK data** (`Cmax = N/A`, `fu = N/A`, `%F = N/A`, `t1/2 = N/A`, `AUC = N/A`).

#### 2. RDKit Physicochemical & Structural Alert Profile
- **MW**: `238.63` Da | **ALogP**: `1.62` | **TPSA**: `96.18` A2
- **HBD / HBA / RotB**: `3 / 2 / 2` | **Formal Charge**: `0`
- **Ro5 Violations**: `0` | **QED**: `0.7417`
- **RDKit PAINS**: `0` | **RDKit Brenk**: `0` | **ChEMBL Structural Alerts**: `0`

#### 3. ChEMBL & PubChem Bioactivity Evidence
  - `Glutamate receptor ionotropic, NMDA 1` (`CHEMBL330`, Rattus norvegicus): `IC50 = 810.0 nM`, pChEMBL=6.09 — Inhibition of [3H]L-689,560 binding to Glycine site of NMDA receptor of rat cortical membranes (DOI:10.1016/S0960-894X(00)80444-8)

#### 4. Exposure Assessment & Next Steps
Preclinical 3-carbamoyl-6-chloro-1H-indole-2-carboxylic acid fragment (`CHEMBL42415`, `CID:44289108`, `PD181316`) from `CHEMBL1126381` (1992, DOI `10.1016/S0960-894X(00)80444-8`), with 0 human PK/trials (`ClinicalTrials=0`, `EuropePMC=0`, `OpenFDA=0`). Although Ro5-compliant (MW 238.63, ALogP 1.62, TPSA 96.18 A2, HBD 3, HBA 2, QED 0.7417, 0 PAINS/Brenk/ChEMBL alerts), ChEMBL documents potent sub-micromolar off-target antagonism at the rat cortical NMDA receptor glycine site (`CHEMBL330`, `[3H]L-689,560` binding `IC50 = 810.0 nM`, `pChEMBL = 6.09`). NMDA glycine-site blockade carries CNS neurobehavioral/psychotomimetic liability and confounds chronic aging indications.

**Recommendation**: **Safety block** (`PK_SAFETY_BLOCK`) — do not advance the intact 2-carboxyindole core; retain only decarboxylated/non-NMDA analogs (e.g., Wave 1 NNMT series lacking the 2-COOH pharmacophore) verified clean at human GluN1/NMDA.