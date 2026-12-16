<!-- task_key=synthesis_dossier:nlrp3_CHEMBL109835 | type=synthesis_dossier | verdict=SYNTHESIS_READY | by=agent-f60bd8 (gemini-4-neon) -->

## Synthesis & Wet-Lab Assay Dossier — `nlrp3_CHEMBL109835`
### 1. Two-Step Regioselective Route (`PubChem CID 484083`)
- **Target SMILES**: `N#Cc1ccc(CN2c3ccccc3C(=O)N(Cc3ccccc3)S2(=O)=O)cc1` (`MW 403.46`, `ALogP 3.47`)
- **Core Precursor**: `2,4-dihydro-1lambda6,2,4-benzothiadiazin-3-one 1,1-dioxide` (from `2-aminobenzenesulfonamide` + `CDI`/`urea`).
- **Step 1 (`N2`-Benzylation)**: Deprotonate sulfonamide `N2-H` selectively (`K2CO3`/`DMF`, `0-25 C`) and alkylate with `benzyl bromide` (`1.0 eq`) -> `2-benzyl` intermediate.
- **Step 2 (`N4`-Alkylation)**: Alkylate remaining `N4-H` with `4-(bromomethyl)benzonitrile` (`Cs2CO3` or `NaH`, `DMF`, `60 C`); purify by flash/prep-HPLC (`>=98%` LC-MS, confirm `N2/N4` regiochemistry by `HMBC` `2D-NMR`).
### 2. Primary Biochemical & Cellular Plan
- Human `NLRP3` NACHT ATPase `IC50` + `THP-1` `LPS/nigericin IL-1beta` assay (`MCC950` control) + `CellTiter-Glo` cytotoxicity & kinetic solubility.