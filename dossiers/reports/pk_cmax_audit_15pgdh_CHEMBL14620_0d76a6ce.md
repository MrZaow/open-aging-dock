<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL14620 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

### PK & Exposure Audit: `15pgdh_CHEMBL14620` (CHEMBL14620)
- **Target**: `15pgdh` | **Source / Phase**: ChEMBL37 (Catalog) | **Verdict**: **`PK_LOW_EXPOSURE`**
- **InChIKey**: `ZVKLXBGAMYJVLE-UHFFFAOYSA-N` | **PubChem CID**: `462844`

#### 1. Human Clinical PK & Regulatory Coverage (Live HTTP)
- **ClinicalTrials.gov v2**: 0 trials found.
- **OpenFDA (Label / FAERS)**: 0 label hits, 0 FAERS event hits.
- **EuropePMC (ID / InChIKey search)**: 0 direct hits (ChEMBL literature linked via curated document PMIDs/DOIs).
- **Human PK Parameters**: **0 human PK data** (`Cmax = N/A`, `fu = N/A`, `%F = N/A`, `t1/2 = N/A`, `AUC = N/A`).

#### 2. RDKit Physicochemical & Structural Alert Profile
- **MW**: `326.37` Da | **ALogP**: `4.01` | **TPSA**: `70.67` A2
- **HBD / HBA / RotB**: `2 / 5 / 4` | **Formal Charge**: `0`
- **Ro5 Violations**: `0` | **QED**: `0.7089`
- **RDKit PAINS**: `0` | **RDKit Brenk**: `0` | **ChEMBL Structural Alerts**: `0`

#### 3. ChEMBL & PubChem Bioactivity Evidence
  - `Human immunodeficiency virus type 1 protease` (`CHEMBL243`, Human immunodeficiency virus 1): `IC50 = 6000.0 nM`, pChEMBL=5.22 — In vitro inhibitory activity against HIV-1 protease(PR). (DOI:10.1016/0960-894X(96)00185-0)

#### 4. Exposure Assessment & Next Steps
Preclinical 3-(benzylthio)-4-hydroxy-6-(2-hydroxyphenyl)-2H-pyran-2-one (`CHEMBL14620`, `CID:462844`) from `CHEMBL1149949` (1996, DOI `10.1016/0960-894X(96)00185-0`) with 0 human PK/trials. RDKit descriptors are Ro5-compliant (MW 326.37, ALogP 4.01, TPSA 70.67 A2, HBD 2, HBA 5, RotB 4, QED 0.7089) with 0 PAINS, 0 Brenk, and 0 ChEMBL alerts. Its sole ChEMBL bioactivity is weak viral HIV-1 protease inhibition (`IC50 = 6000.0 nM`, `pChEMBL = 5.22`), with zero mammalian off-targets or 15-PGDH/PK data. The ortho-phenol and acidic 4-hydroxy-2-pyrone enol motifs present likely Phase II glucuronidation/sulfation (UGT/SULT) clearance liabilities.

**Recommendation**: Profile human 15-PGDH IC50, human hepatocyte UGT/SULT clearance, plasma fu, and rodent PO/IV bioavailability.