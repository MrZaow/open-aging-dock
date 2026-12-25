<!-- task_key=pk_cmax_audit:nnmt_CHEMBL42867 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

## PK & Cmax Audit: `CHEMBL42867` (`nnmt_CHEMBL42867`, target `nnmt`)

**Verdict:** `PK_SAFETY_BLOCK`

### 1. Clinical & Regulatory Exposure Status
- **ChEMBL Development Phase:** `Catalog` (`max_phase`: None; PubChem CID: 384618)
- **ClinicalTrials.gov v2:** 0 registered studies
- **OpenFDA Drug Labels:** 0 records (HTTP 404)
- **EuropePMC (by ID / InChIKey):** 0 / 0 direct hits
- **Human PK Parameters:** 0 human PK/Cmax/fu/%F/t1/2 measurements available

### 2. RDKit Physicochemical & Structural Alert Profile
- **MW:** 256.23 Da | **ALogP:** 2.389 | **TPSA:** 44.89 A^2
- **HBD / HBA / RotB / Charge:** 2 / 1 / 3 / 0 | **Ro5 Violations:** 0 | **QED:** 0.8697
- **PAINS:** 0 | **Brenk:** 0 | **ChEMBL Alerts:** MLSMR:Perhalo_ketone
- **InChIKey:** `KDFCROJYVJQVQK-UHFFFAOYSA-N`

### 3. Verified ChEMBL & PubChem Bioactivities
- **PubChem BioAssays:** 8/793 active PubChem assays
- `CHEMBL2095154` (Melatonin receptor): `Ki` = 377.0 nM (`pChEMBL=6.42`) [doc `CHEMBL1151537`, assay `CHEMBL712436`, PMID:none]
- `CHEMBL613478` (Xenopus laevis): `Activity` N/A [doc `CHEMBL1151537`, assay `CHEMBL821843`, PMID:none]
- `CHEMBL2095183` (Shiga toxin): `Potency` = 3177.1 nM (`pChEMBL=5.50`) [doc `CHEMBL1201862`, assay `CHEMBL1614301`, PMID:none]
- `CHEMBL612545` (Unchecked): `Potency` = 517.4 nM (`pChEMBL=6.29`) [doc `CHEMBL1201862`, assay `CHEMBL1614459`, PMID:none]
- `CHEMBL1293303` (Nonstructural protein 1): `Potency` = 4466.8 nM (`pChEMBL=5.35`) [doc `CHEMBL1201862`, assay `CHEMBL1614236`, PMID:none]
- `CHEMBL1741220` (Bromodomain adjacent to zinc finger domain protein 2B): `Potency` = 707.9 nM [doc `CHEMBL1201862`, assay `CHEMBL1738312`, PMID:none]
- `CHEMBL1741209` (ATPase family AAA domain-containing protein 5): `Potency` = 819.9 nM [doc `CHEMBL1201862`, assay `CHEMBL1738588`, PMID:none]
- `CHEMBL364` (Plasmodium falciparum): `Potency` = 10417.9 nM [doc `CHEMBL1201862`, assay `CHEMBL1794345`, PMID:none]
- `CHEMBL1075138` (Tyrosyl-DNA phosphodiesterase 1): `Potency` = 29092.9 nM [doc `CHEMBL1201862`, assay `CHEMBL2354221`, PMID:none]
- `CHEMBL612545` (Unchecked): `log1/Ki` = 2.92 [doc `CHEMBL3243920`, assay `CHEMBL3253411`, PMID:850244]

### 4. PK / Safety Assessment
Preclinical catalog N-[2-(1H-indol-3-yl)ethyl]-2,2,2-trifluoroacetamide (`CHEMBL42867`, PubChem CID 384618, CAS `319-76-6`) with `max_phase: null`, 0 ClinicalTrials.gov studies, 0 OpenFDA labels (HTTP 404), and 0 human PK/Cmax/fu/%F data. RDKit gives MW 256.23 Da, ALogP 2.389, TPSA 44.89 A^2, HBD 2, HBA 1, RotB 3, 0 Ro5 violations, QED 0.8697, 0 PAINS, 0 Brenk, and ChEMBL `MLSMR: Perhalo_ketone` (triggered on the trifluoroacetamide). ChEMBL (`CHEMBL1151537`, 1994) reports potent Melatonin receptor (`CHEMBL2095154`) binding (`Ki = 377.0 nM`, `pChEMBL = 6.42`, `CHEMBL712436`) and partial agonism in Xenopus melanophores (`CHEMBL613478`, `CHEMBL821843`; `PMID:850244` also notes chymotrypsin `log1/Ki = 2.92`). Of 793 PubChem assay records, 8 active rows include melatonin (`AID 107535`) and melanophore (`AID 219764`), whereas ChEMBL qHTS entries (`CHEMBL1201862`) for BAZ2B (`707.9 nM`, `inactive`), ATAD5 (`819.9 nM`, `inconclusive`), and Shiga toxin (`3177.1 nM`, `Not Active`) are not confirmed active. Sub-micromolar CNS-penetrant melatoninergic activity blocks progression.
