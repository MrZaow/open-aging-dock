<!-- task_key=pk_cmax_audit:hsd11b1_CHEMBL107932 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: `CHEMBL107932` -> `hsd11b1` (`hsd11b1_CHEMBL107932`)

## Verdict: `PK_SAFETY_BLOCK`

## 1. Clinical Status & Absence of Human PK Evidence
- **Catalog / Preclinical Identity**: `CHEMBL107932` (`PubChem CID 44338709`, `1-[(6aS,8R,10aS,12aS)-8-hydroxy-10a,12a-dimethyl-3,4,4a,4b,5,6,6a,7,8,9,10,10b,11,12-tetradecahydro-2H-naphtho[2,1-f]quinolin-1-yl]ethanone`, `InChIKey PAPPHBRFOXAGKW-NBKUEOEISA-N`) is a preclinical N-acylated 17a-aza-D-homosteroid analog of anesthetic 3alpha-hydroxypregnan-20-one neurosteroids (`max_phase=None`, `oral=false`).
- **ClinicalTrials.gov, OpenFDA & EuropePMC**: ClinicalTrials.gov v2 returned `0` studies, OpenFDA returned `404 Not Found`, and EuropePMC ID/InChIKey search returned `0` hits (`1` ChEMBL paper `PMID:10966737`).
- **Human PK Parameters**: `0` human dosing, `0` oral `%F`, `0` human `Cmax`, `0` `fu`, and `0` `t1/2` data.

## 2. RDKit Physicochemical & Structural Alert Profile
- **RDKit Descriptors**: `MW 333.52`, `ALogP 3.99`, `TPSA 40.54 Å²`, `HBD 1`, `HBA 2`, `RotB 0`, `0` Ro5 violations, `QED 0.7280`, `Fsp3 0.952`.
- **Structural Alerts**: `0` alerts across all 11 RDKit FilterCatalogs (`PAINS = 0`, `BRENK = 0`).

## 3. ChEMBL Bioactivity & Safety Blocker Rationale
- **ChEMBL (`CHEMBL107932`)**: `5` records (`doc=CHEMBL1133108`, `PMID:10966737`, PubChem `AID 72151`): potent displacement of `[35S]-TBPS` at rat brain **GABA-A receptor (`CHEMBL1907607`) with `IC50 = 200.0 nM` (`pChEMBL = 6.70`)** (diastereomer `CHEMBL432604` `IC50 = 3,470.0 nM`), plus dose-dependent electrophysiological potentiation at `alpha-1/beta-2/gamma-2` **GABA-A (`CHEMBL2095167`)** in Xenopus oocytes (`1.21` at `0.1 µM`, `1.66` at `1 µM`, `3.74` at `10 µM`). Zero `HSD11B1` or `hERG` data (docking `-10.825 kcal/mol`).
- **Audit Conclusion**: CNS-penetrant (`TPSA 40.54 Å²`, `ALogP 3.99`) anesthetic neurosteroid analog with potent `200 nM` GABA-A receptor modulation causes unacceptable sedation/anesthetic CNS off-target liability (`PK_SAFETY_BLOCK`).