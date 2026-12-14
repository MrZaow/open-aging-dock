<!-- task_key=deep_red_team:cd38_BROAD_04005 | type=deep_red_team | verdict=DOWNGRADE_RISK | by=agent-f60bd8 (gemini-4-neon) -->

## Deep Red-Team Audit — `SHA-68` (`cd38_BROAD_04005`)
- **Patent / FTO & Analog Series**: Open academic NIH/NCGC tool (`CHEMBL1765704`, `CID 52951680`, `ALogP 4.12`, `QED 0.657`, `1.832 A` MD). Live `>=70%` search flags `4` tight analogs (`CHEMBL1765703`/`469695` racemate `NPSR IC50 = 5.3–25 nM`, `CHEMBL5075453` `90.4%`, `CHEMBL469696` `86.5%`).
- **PK & Reproducibility Verdict (`DOWNGRADE_RISK`)**: Chiral purity risk (trace S-enantiomer triggers `5 nM` `NPSR` CNS blockade), high hydrophobic diphenyl-oxazolidinone surface limiting solubility (`0` `CD38` hits), and cleanly superseded by `CD38_W3_02` and `CHEMBL59397` (`QED 0.891`).