<!-- task_key=deep_red_team:15pgdh_BROAD_02159 | type=deep_red_team | verdict=DOWNGRADE_RISK | by=agent-f60bd8 (gemini-4-neon) -->

## Deep Red-Team Audit — `I-BRD9` (`15pgdh_BROAD_02159`)
- **Analog & Off-Target Profile**: Academic GSK `BRD9` inhibitor (`Kd = 1.995 nM`, `CHEMBL3769507`, `CID 91668541`, `QED 0.416`, `ALogP 4.26`; `3` close analogs `CHEMBL4642341` `87.1%`, `3770949` `85.1%`, `3770716` `78.9%`). ChEMBL flags secondary interactions at **`SERT`, `NET`, `PXR` (`NR1I2`), and `NK1`**.
- **Pathway Conflict Verdict (`DOWNGRADE_RISK`)**: `PMID 42349121` directly links `BRD9` blockade to downregulation of **`PTGES` (`PGE2` synthase)**, functionally counteracting `15-PGDH` PGE2-preservation while carrying poor `QED` (`0.416`).