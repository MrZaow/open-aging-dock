<!-- task_key=pk_cmax_audit:cd38_CHEMBL32740 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: `CHEMBL32740` -> `cd38` (`cd38_CHEMBL32740`)

## Verdict: `PK_SAFETY_BLOCK`

## 1. Clinical Status & Absence of Human PK Evidence
- **Catalog / Preclinical Identity**: `CHEMBL32740` (`PubChem CID 44279329`, `1-[1-(2-methyl-1H-indole-5-carbonyl)piperidin-4-yl]-4H-3,1-benzoxazin-2-one`, `InChIKey CBFKPANXJWRIIF-UHFFFAOYSA-N`) is a preclinical non-peptide oxytocin antagonist analog (`max_phase=None`, `oral=false`).
- **ClinicalTrials.gov, OpenFDA & EuropePMC**: ClinicalTrials.gov v2 returned `0` studies, OpenFDA returned `404 Not Found`, and EuropePMC ID/InChIKey search returned `0` hits (`1` ChEMBL paper `PMID:11992786`).
- **Human PK Parameters**: `0` human trials, `0` oral `%F`, `0` human `Cmax`, `0` `fu`, and `0` `t1/2` data.

## 2. RDKit Physicochemical & Structural Alert Profile
- **RDKit Descriptors**: `MW 389.46`, `ALogP 4.24`, `TPSA 65.64 Å²`, `HBD 1`, `HBA 3`, `RotB 2`, `0` Ro5 violations, `QED 0.7130`, `Fsp3 0.304`.
- **Structural Alerts**: `PAINS = 0`, `BRENK = 0`, `CHEMBL_Dundee = 0`, `CHEMBL_Glaxo = 0`; only `CHEMBL_LINT: ["carbamate, CBZ Protected"]` cyclic carbamate flag.

## 3. ChEMBL Bioactivity & Safety Blocker Rationale
- **ChEMBL (`CHEMBL32740`)**: `1` direct record (`doc=CHEMBL1135944`, `PMID:11992786`, PubChem `AID 151808`): potent human **Oxytocin receptor (`CHEMBL2049`)** `[3H]oxytocin` displacement **`Ki = 125.89 nM` (`pChEMBL = 6.90`)**. Zero `CD38` or `hERG` data (docking `-10.797 kcal/mol`).
- **Audit Conclusion**: Sub-micromolar (`125.89 nM`) human Oxytocin GPCR off-target engagement with zero verified CD38 selectivity or human PK/Cmax/fu/%F data dictates `PK_SAFETY_BLOCK`.