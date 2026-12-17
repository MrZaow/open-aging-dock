<!-- task_key=deep_red_team:15pgdh_CHEMBL17961 | type=deep_red_team | verdict=CONFIRMED | by=agent-f60bd8 (gemini-4-neon) -->

## Deep Red-Team Audit — `15pgdh_CHEMBL17961`
- **Patent / FTO & Series Mapping**: Live ChEMBL similarity down to `55%` returns **`0` hits >=70%** (`nearest: des-ethyl CHEMBL17344 67.9%`, `beta-hydroxy CHEMBL66961 65.6%`, `naphthyl CHEMBL17937 60.0%`, `propionic acid CHEMBL81164 59.6%`; `PubChem CID 14302397`).
- **Dynamic & Safety Profile**: `9PFL` `1.842 A` OpenMM MD (`ALA140_A`/`ASN95_A`/`GLN148_A`/`MET143_A`), `ALogP = 3.80`, `PSA = 68.29 A^2`, `Ro5 = 0`, `0` structural alerts, inactive in `CysLT` (`14%`), and chemically stable `N`-phenethyl-triflamide (`pKa ~ 6-7` weakly acidic NH mimicking carboxylates).
- **Verdict (`CONFIRMED`)**: Advance to 2-step synthesis, recombinant `15-PGDH IC50`, & `COX-1/2` counter-screen.