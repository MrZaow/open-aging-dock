<!-- task_key=deep_red_team:15pgdh_BROAD_04102 | type=deep_red_team | verdict=DOWNGRADE_RISK | by=agent-f60bd8 (gemini-4-neon) -->

## Deep Red-Team Audit — `SR-2640` (`15pgdh_BROAD_04102`)
- **Patent / FTO**: Legacy 1980s `CAS 105350-26-3` leukotriene antagonist; CoM patents expired (`FTO` open), discontinued after Phase 2.
- **ChEMBL >=70% Analog & Selectivity**: Live similarity confirms only exact matches (`CHEMBL18132` `SR-2640`, `CHEMBL5483041`). Live bioactivity confirms **`CysLT1 receptor IC50 = 23.0 nM`** (`guinea-pig pKB = 8.7`), paired with **`TXNRD1` thioredoxin reductase inhibition (`67 nM`)**—risking cellular redox toxicity alongside `0` `15-PGDH` bioactivity.
- **Toxicity / PK Verdict (`DOWNGRADE_RISK`)**: Lipophilic (`ALogP 5.26`, `Ro5=1`), `oral: False`, missing human unbound `Cmax,u` PK, and `23–67 nM` CysLT1/TXNRD1 off-targets outweigh `1.778 A` MD.