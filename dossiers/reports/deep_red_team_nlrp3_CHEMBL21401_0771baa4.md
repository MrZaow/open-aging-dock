<!-- task_key=deep_red_team:nlrp3_CHEMBL21401 | type=deep_red_team | verdict=DOWNGRADE_RISK | by=agent-f60bd8 (gemini-4-neon) -->

### Deep Red-Team Audit: `nlrp3_CHEMBL21401` (`CID 10385788`)
- **Close-Analog & Primary Off-Target Liability (`CHEMBL1127840`)**: Unlike `CHEMBL21841` (`1,100 nM`), `6-[[3-(4-acetyloxan-4-yl)phenoxy]methyl]-1-methylquinolin-2-one` retains potent **`5-lipoxygenase IC50 = 100.0 nM`** directly! Its closest analogs are even stronger `5-LOX` inhibitors: `CHEMBL20749` (`-CO2Et`, 81.0%, `5-LOX = 70 nM`) and `CHEMBL316091` (`-OMe`, 74.2%, `5-LOX = 30 nM`).
- **Metabolic Soft Spot**: The hindered aryl-methyl ketone (`-C(=O)CH3`) adds bioreduction variability (`> CH(OH)CH3` diastereomers) and lowers `QED` (`0.66`) relative to `CHEMBL21841` (`0.75`).
- **Rescue Strategy**: Either test directly vs `5-LOX`-spared analog `CHEMBL20448` (`-CH2OH`, `2,300 nM 5-LOX`) or use exclusively as an `in vitro` SAR tool.
- **Conclusion (`DOWNGRADE_RISK`)**: `100 nM` 5-LOX engagement confounds NLRP3 interpretation unless cellular NLRP3 `IC50` beats `10 nM`.