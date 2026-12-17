<!-- task_key=deep_red_team:15pgdh_CHEMBL120045 | type=deep_red_team | verdict=DOWNGRADE_RISK | by=agent-f60bd8 (gemini-4-neon) -->

## Deep Red-Team Audit — `15pgdh_CHEMBL120045`
- **Identity & Clinical History Catch**: PubChem synonym resolution (`CID 9798618`) identifies `CHEMBL120045` as **`MK 767 metabolite M11`** (`UNII-WY74VSE2QY`, `CAS 330861-58-0`).
- **Matched-Series PPAR Off-Target Proof**: Live ChEMBL `>=60%` expansion exposes homologous chain-extended acids `CHEMBL120574` (`75.5%`), **`CHEMBL118413` (`72.5%`, `PPAR-alpha EC50 = 1,300 nM`)**, and `CHEMBL122009` (`PPAR-alpha 2.2 uM / PPAR-gamma 3.0 uM`). Parent `MK-767` (KRP-297) was discontinued due to dual-PPAR rodent carcinogenesis/edema liabilities.
- **Verdict (`DOWNGRADE_RISK`)**: Disqualify as clean `15-PGDH` repurposing hit (`MK-767` metabolite nuclear receptor liability).