<!-- task_key=pk_cmax_audit:hsd11b1_CHEMBL110733 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: `CHEMBL110733` -> `hsd11b1` (`hsd11b1_CHEMBL110733`)

## Verdict: `PK_LOW_EXPOSURE`

## 1. Clinical Status & Absence of Human PK Evidence
- **Catalog / Preclinical Identity**: `CHEMBL110733` (`PubChem CID 44337934`, `(8-methyl-8-azabicyclo[3.2.1]octan-3-yl) 9H-fluorene-1-carboxylate`, `InChIKey DNFDUBKLAGVOOT-UHFFFAOYSA-N`) is a preclinical tropane ester from a zatosetron SAR series (`max_phase=None`, `oral=false`).
- **ClinicalTrials.gov, OpenFDA & EuropePMC**: ClinicalTrials.gov v2 returned `0` studies, OpenFDA returned `404 Not Found`, and EuropePMC ID/InChIKey search returned `0` hits (`1` ChEMBL paper `PMID:1732548`).
- **Human PK Parameters**: `0` human dosing, `0` oral `%F`, `0` human `Cmax`, `0` `fu`, and `0` `t1/2` data; plasma esterase hydrolysis liability on the tropane carboxylate ester.

## 2. RDKit Physicochemical & Structural Alert Profile
- **RDKit Descriptors**: `MW 333.43`, `ALogP 4.04`, `TPSA 29.54 Å²`, `HBD 0`, `HBA 3`, `RotB 2`, `0` Ro5 violations, `QED 0.6630`, `Fsp3 0.409`.
- **Structural Alerts**: `PAINS = 0`, `BRENK = 0`, `CHEMBL_Dundee = 0`, `CHEMBL_Glaxo = 0`; only `CHEMBL_MLSMR: ["Ester"]`.

## 3. ChEMBL Bioactivity & Off-Target Assessment
- **ChEMBL (`CHEMBL110733`)**: `1` in vivo rat record (`doc=CHEMBL1125286`, `PMID:1732548`): **`51.0%` inhibition of 5-HT-induced bradycardia** (`CHEMBL2094116`, `5-HT3` receptor) after `1,000 µg/kg` (`1 mg/kg`) IV administration in urethane-anesthetized rats. Zero nM potency, zero `HSD11B1`, and zero `hERG` data (docking `-10.785 kcal/mol`).
- **Audit Conclusion**: Preclinical esterase-labile tropane ester with `0` human PK/Cmax/fu/%F data and no quantitative nM toxic/cytotoxic/hERG alert warrants `PK_LOW_EXPOSURE`.