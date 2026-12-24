<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL3310190 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

### PK & Exposure Audit: `15pgdh_CHEMBL3310190` (CHEMBL3310190)
- **Target**: `15pgdh` | **Source / Phase**: ChEMBL37 (Catalog) | **Verdict**: **`PK_LOW_EXPOSURE`**
- **InChIKey**: `QCIUKBRMFPOUOI-UHFFFAOYSA-N` | **PubChem CID**: `118706334`

#### 1. Human Clinical PK & Regulatory Coverage (Live HTTP)
- **ClinicalTrials.gov v2**: 0 trials found.
- **OpenFDA (Label / FAERS)**: 0 label hits, 0 FAERS event hits.
- **EuropePMC (ID / InChIKey search)**: 0 direct hits (ChEMBL literature linked via curated document PMIDs/DOIs).
- **Human PK Parameters**: **0 human PK data** (`Cmax = N/A`, `fu = N/A`, `%F = N/A`, `t1/2 = N/A`, `AUC = N/A`).

#### 2. RDKit Physicochemical & Structural Alert Profile
- **MW**: `345.4` Da | **ALogP**: `4.44` | **TPSA**: `59.31` A2
- **HBD / HBA / RotB**: `1 / 3 / 3` | **Formal Charge**: `0`
- **Ro5 Violations**: `0` | **QED**: `0.7634`
- **RDKit PAINS**: `0` | **RDKit Brenk**: `0` | **ChEMBL Structural Alerts**: `0`

#### 3. ChEMBL & PubChem Bioactivity Evidence
  - `HepG2` (`CHEMBL395`, Homo sapiens): `IC50 = 29.3 ug.mL-1` — Cytotoxicity against human HepG2 cells after 48 hrs by MTT method (PMID:24657569)
  - `HeLa` (`CHEMBL399`, Homo sapiens): `IC50 = 38.3 ug.mL-1` — Cytotoxicity against human HeLa cells after 48 hrs by MTT method (PMID:24657569)
  - `NON-PROTEIN TARGET` (`CHEMBL3879801`, N/A): `IC50 = 47.7 ug.mL-1` — Cytotoxicity against human HCT116 cells after 48 hrs by MTT method (PMID:24657569)
  - `MCF7` (`CHEMBL387`, Homo sapiens): `IC50 = 27.5 ug.mL-1` — Cytotoxicity against human MCF7 cells after 48 hrs by MTT method (PMID:24657569)
  - `HCT-116` (`CHEMBL394`, Homo sapiens): `Activity = N/A ` — Induction of apoptosis in human HCT116 cells assessed as cytochrome C accumulation by immunoblotting analysis (PMID:24657569)
  - `HCT-116` (`CHEMBL394`, Homo sapiens): `Activity = N/A ` — Induction of apoptosis in human HCT116 cells assessed as increase in total caspase level relative to control (PMID:24657569)

#### 4. Exposure Assessment & Next Steps
Preclinical 3-benzamido-5-(5,6,7,8-tetrahydronaphthalen-2-yl)furan-2(3H)-one catalog compound (`CHEMBL3310190`, `CID:118706334`) from `PMID:24657569` (2014). It shows moderate 48 h MTT cytotoxicity across four human cell lines (`MCF7` IC50 = 27.5 ug/mL, `HepG2` IC50 = 29.3 ug/mL, `HeLa` IC50 = 38.3 ug/mL, `HCT116` IC50 = 47.7 ug/mL; ~80-138 uM) alongside qualitative intrinsic apoptosis markers (cytochrome C accumulation and caspase elevation in `HCT-116`). Although RDKit PAINS/Brenk and ChEMBL structural alerts are 0 and Ro5=0 (MW 345.40, ALogP 4.44, TPSA 59.31 A2, QED 0.7634), no human PK, plasma protein binding (fu), oral bioavailability (%F), hERG, or 15-PGDH biochemical/cellular potency data exist.

**Recommendation**: Quantify human 15-PGDH IC50 to determine whether a therapeutic window exists below the ~80-85 uM HepG2/MCF7 cytotoxicity threshold, and profile kinetic solubility, HLM/MLM CLint, plasma fu, and hERG.