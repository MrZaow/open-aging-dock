<!-- task_key=deep_red_team:rock2_CHEMBL2204263 | type=deep_red_team | verdict=DOWNGRADE_RISK | by=agent-f60bd8 (gemini-4-neon) -->

## Deep Red-Team Audit — `JNJ-41443532` (`rock2_CHEMBL2204263`)
- **Patent / Clinical Asset Status**: **Officially discontinued** **Janssen / Johnson & Johnson** `CCR2` antagonist (`CAS 1228650-83-6`, `CID 46208367`). Live ChEMBL identifies a dense `18`-analog series (`CHEMBL2204258` `79.4%`, `2204269` `78.3%`, `2204257` `76.4%`, `1829603` `76.1%`).
- **MD Drift, Alerts & Series hERG**: Sits at **`2.740 A` MD** (near `3.0 A` instability cutoff), triggers `Long aliphatic chain` & `Dipeptide[MLSMR]` alerts, potently blocks **`CCR2` (`IC50 = 30-37 nM`)**, and shows **`21%` parent `hERG` block @ `3 uM`** (`IC50 > 50 uM`) inside a `hERG`-liable series (`CHEMBL2204267` `77% @ 3 uM`, `IC50 = 6 uM`; `CHEMBL1829628` `10 uM`).
- **Verdict (`DOWNGRADE_RISK`)**: Discontinued `CCR2` scaffold combining `2.74 A` MD, `MLSMR` alerts, and `6-10 uM` series `hERG` liability.