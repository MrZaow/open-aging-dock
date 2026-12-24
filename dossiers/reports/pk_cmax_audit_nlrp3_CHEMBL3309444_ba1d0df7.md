<!-- task_key=pk_cmax_audit:nlrp3_CHEMBL3309444 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

### PK & Exposure Audit: `nlrp3_CHEMBL3309444` (CHEMBL3309444)
- **Target**: `nlrp3` | **Source / Phase**: ChEMBL37 (Catalog) | **Verdict**: **`PK_SAFETY_BLOCK`**
- **InChIKey**: `IFYRDAMGDDMFTC-UHFFFAOYSA-N` | **PubChem CID**: `118705848`

#### 1. Human Clinical PK & Regulatory Coverage (Live HTTP)
- **ClinicalTrials.gov v2**: 0 trials found.
- **OpenFDA (Label / FAERS)**: 0 label hits, 0 FAERS event hits.
- **EuropePMC (ID / InChIKey search)**: 0 direct hits (ChEMBL literature linked via curated document PMIDs/DOIs).
- **Human PK Parameters**: **0 human PK data** (`Cmax = N/A`, `fu = N/A`, `%F = N/A`, `t1/2 = N/A`, `AUC = N/A`).

#### 2. RDKit Physicochemical & Structural Alert Profile
- **MW**: `419.43` Da | **ALogP**: `4.36` | **TPSA**: `75.76` A2
- **HBD / HBA / RotB**: `1 / 4 / 3` | **Formal Charge**: `0`
- **Ro5 Violations**: `0` | **QED**: `0.6856`
- **RDKit PAINS**: `0` | **RDKit Brenk**: `0` | **ChEMBL Structural Alerts**: `0`

#### 3. ChEMBL & PubChem Bioactivity Evidence
  - `Prostaglandin G/H synthase 2` (`CHEMBL230`, Homo sapiens): `IC50 = 14580.0 nM`, pChEMBL=4.84 — Inhibition of COX2 (unknown origin) by solid phase ELISA method (PMID:24934992)
  - `Prostaglandin G/H synthase 1` (`CHEMBL221`, Homo sapiens): `IC50 = 19020.0 nM`, pChEMBL=4.72 — Inhibition of COX1 (unknown origin) by solid phase ELISA method (PMID:24934992)
  - `HeLa` (`CHEMBL399`, Homo sapiens): `GI50 = 49830.0 nM` — Antiproliferative activity against human HeLa cells after 24 hrs by MTT assay (PMID:24934992)
  - `Unchecked` (`CHEMBL612545`, N/A): `IC50 = 1150.0 nM`, pChEMBL=5.94 — Inhibition of mouse B-Raf V600E mutant assessed as as reduction in human N-terminal His-tagged MEK1 phosphorylation pre-incubated with compound for 1 hr (PMID:24934992)
  - `Unchecked` (`CHEMBL612545`, N/A): `Ratio IC50 = 1.3 ` — Selectivity index, ratio of IC50 for COX1 (unknown origin) to IC50 for COX2 (unknown origin) (PMID:24934992)
  - `NON-PROTEIN TARGET` (`CHEMBL3879801`, N/A): `GI50 = 1090.0 nM` — Antiproliferative activity against human WM266.4 cells after 24 hrs by MTT assay (PMID:24934992)

#### 4. Exposure Assessment & Next Steps
Preclinical celecoxib-derived pyrazoline sulfonamide (`CHEMBL3309444`, `CID:118705848`) from `PMID:24934992` (2014) with 0 human PK/trials. Although RDKit/ChEMBL structural alerts are 0 (MW 419.43, ALogP 4.36, TPSA 75.76 A2, Ro5=0, QED 0.6856), ChEMBL documents potent low-micromolar antiproliferative cytotoxicity against human **WM266.4 melanoma cells (`GI50 = 1090.0 nM`, 24 h MTT)** and **mouse B-Raf V600E kinase inhibition (`IC50 = 1150.0 nM`, `pChEMBL = 5.94`)**, alongside weaker HeLa cytotoxicity (`GI50 = 49830.0 nM`) and human `COX-2` / `COX-1` inhibition (`IC50 = 14580.0 nM` and `19020.0 nM`). Cytotoxic B-Raf/antiproliferative activity at ~1.1 uM is incompatible with safe chronic anti-inflammatory NLRP3 dosing.

**Recommendation**: **Safety block** (`PK_SAFETY_BLOCK`) — deprioritize due to ~1.1 uM cellular antiproliferation and B-Raf V600E kinase off-target activity.