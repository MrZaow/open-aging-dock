<!-- task_key=pk_cmax_audit:maob_CHEMBL116731 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

### PK & Exposure Audit: `maob_CHEMBL116731` (CHEMBL116731)
- **Target**: `maob` | **Source / Phase**: ChEMBL37 · MacBook-Air-de-Robin (Catalog) | **Verdict**: **`PK_LOW_EXPOSURE`**
- **InChIKey**: `MTAUAWKHMHWPLS-UHFFFAOYSA-N`

#### 1. Human Clinical PK & Regulatory Coverage (Live HTTP)
- **ClinicalTrials.gov v2**: 0 trials found (`NCT`: none).
- **OpenFDA (Label / FAERS)**: 0 label / 0 event records (HTTP 404).
- **EuropePMC (exact ID / InChIKey)**: 0 indexed publications for this exact structure.
- **Human PK Parameters**: **0 human PK data** (`Cmax = N/A`, `fu = N/A`, `%F = N/A`, `t1/2 = N/A`, `AUC = N/A`).

#### 2. RDKit Physicochemical & Structural Alert Profile
- **MW**: `375.32` Da | **ALogP**: `5.01` | **TPSA**: `50.19` A2
- **HBD / HBA / RotB**: `1 / 3 / 1` | **Formal Charge**: `0`
- **Ro5 Violations**: `1` | **QED**: `0.6085`
- **RDKit PAINS**: `0` | **RDKit Brenk**: `0` | **ChEMBL Structural Alerts**: `Ketone (MLSMR)`

#### 3. PubChem & ChEMBL Bioactivity Evidence
- **PubChem**: CID:633102 | **ChEMBL**: CHEMBL116731
- `Plasmodium berghei` (Plasmodium berghei): `No. of cured mice = 5.0 ` [CHEMBL742795, doc `CHEMBL1126276`]
- `Plasmodium berghei` (Plasmodium berghei): `Delta mean survival time = 8.9 ` [CHEMBL744488, doc `CHEMBL1126276`]
- `Plasmodium berghei` (Plasmodium berghei): `Delta mean survival time = 7.1 ` [CHEMBL746074, doc `CHEMBL1126276`]

#### 4. Exposure Assessment & Next Steps
Catalog compound `CHEMBL116731` (PubChem CID:633102, 7-fluoro-3-[4-(trifluoromethyl)phenyl]-3,4-dihydro-1,9(2H,10H)-acridinedione). RDKit shows MW 375.32, ALogP 5.01 (1 Ro5 violation: ALogP > 5), TPSA 50.19 A2, HBD 1, HBA 3, RotB 1, QED 0.6085, 0 PAINS, 0 Brenk. ChEMBL flags a `Ketone` (`MLSMR`) structural alert (non-cytotoxic screening filter) and records 3 preclinical in vivo antimalarial assays (`CHEMBL1126276`, PMID:1404226; PubChem AIDs 135286/140695/140698) in *Plasmodium berghei*-infected mice (`Mus musculus`) via subcutaneous dosing: 5 cured mice at 640 mg/kg SC, +8.9 days delta mean survival time at 160 mg/kg SC, and +7.1 days at 40 mg/kg SC. Zero human clinical trials, 0 human PK/Cmax/fu/%F, and 0 experimental MAO-B IC50/Ki data exist.

**Recommendation**: Measure human MAO-B vs MAO-A IC50, kinetic aqueous solubility (high lipophilicity ALogP 5.01), Ames/cytotoxicity, and oral brain PK before advancing.