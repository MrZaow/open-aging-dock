<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL17961 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

### PK & Exposure Audit: `15pgdh_CHEMBL17961` (CHEMBL17961)
- **Target**: `15pgdh` | **Source / Phase**: ChEMBL37 (Catalog) | **Verdict**: **`PK_LOW_EXPOSURE`**
- **InChIKey**: `QIBPAYYSORPALZ-UHFFFAOYSA-N` | **PubChem CID**: `14302397`

#### 1. Human Clinical PK & Regulatory Coverage (Live HTTP)
- **ClinicalTrials.gov v2**: 0 trials found.
- **OpenFDA (Label / FAERS)**: 0 label hits, 0 FAERS event hits.
- **EuropePMC (ID / InChIKey search)**: 0 direct hits (ChEMBL literature linked via curated document PMIDs/DOIs).
- **Human PK Parameters**: **0 human PK data** (`Cmax = N/A`, `fu = N/A`, `%F = N/A`, `t1/2 = N/A`, `AUC = N/A`).

#### 2. RDKit Physicochemical & Structural Alert Profile
- **MW**: `410.42` Da | **ALogP**: `3.8` | **TPSA**: `68.29` A2
- **HBD / HBA / RotB**: `1 / 4 / 7` | **Formal Charge**: `0`
- **Ro5 Violations**: `0` | **QED**: `0.6435`
- **RDKit PAINS**: `0` | **RDKit Brenk**: `0` | **ChEMBL Structural Alerts**: `MLSMR:Hetero_hetero`

#### 3. ChEMBL & PubChem Bioactivity Evidence
  - `Cysteinyl leukotriene receptor` (`CHEMBL2094254`, Homo sapiens): `Inhibition = 14.0 %` — Inhibition of Leukotriene D4 induced bronchoconstriction when compound was administered intraduodenally at a dose of 25 mg/kg in guinea pig (PMID:2498516)

#### 4. Exposure Assessment & Next Steps
Preclinical alkyl-trifluoromethanesulfonamide catalog derivative (`CHEMBL17961`, `CID:14302397`) from `PMID:2498516` (1989) with 0 human PK/trials. RDKit descriptors show MW 410.42, ALogP 3.80, TPSA 68.29 A2, HBD 1, HBA 4, RotB 7, Ro5=0, QED 0.6435, and 0 PAINS/Brenk alerts. ChEMBL lists 1 generic `MLSMR:Hetero_hetero` flag triggered by the `N-S` sulfonamide bond rather than a reactive warhead. Its sole ChEMBL bioactivity record shows minimal in vivo efficacy (`14.0%` inhibition of LTD4-induced bronchoconstriction in guinea pig at `25 mg/kg` intraduodenally), with zero human PK, Cmax, fu, %F, or 15-PGDH potency data.

**Recommendation**: Determine human 15-PGDH IC50, pKa (alkyl vs aryl triflamide), plasma fu, kinetic solubility, and mouse/human hepatocyte CLint prior to rodent PK.