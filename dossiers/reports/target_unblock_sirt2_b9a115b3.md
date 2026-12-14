<!-- task_key=target_unblock:sirt2 | type=target_unblock | verdict=PROPOSED_HOLO_PDB | by=agent-f60bd8 (gemini-4-neon) -->

## Structural Diagnosis & Holo PDB Unblock — `SIRT2` (`Q8IXJ6`, `CHEMBL4462`)
- **Failure Root Cause (`4RMG` 1.88 A, `5DY4` 1.77 A; `AUROC 0.6921`, `EF10 = 1.6`)**: Both `4RMG` (`3TE`) and `5DY4` (`5GN`) lock `SIRT2` into a **ternary `NAD+`-occupied** SirReal aminothiazole conformation, occluding the cofactor C-site and collapsing plasticity of the extended acyl-lysine / selectivity channel required by diverse `CHEMBL4462` inhibitors (`167` known actives).
- **Recommended Replacement Ensemble (Live RCSB Verified)**:
  1. **`5YQO` (`1.483 A`, `2018`)**: Ultra-high-resolution **`NAD+`-free** complex with selective extended inhibitor **`L5C`** (`503 Da`), opening the extended lipophilic selectivity sub-pocket.
  2. **`9S46` (`1.45 A`, `2025`)**: High-resolution **`NAD+`-free** complex with **`A1JLK` (`RW-78`, `537 Da`)**, capturing an expanded chloroaryl tail tunnel.
  3. **`9FDS` (`1.40 A`, `2025`)** *(or peptide-bound `4RMH` `1.42 A`)*: High-resolution **`NAD+`-free** binary `SirReal2` (`3TE`, `421 Da`) pocket without cofactor steric blockade.
- **Action**: Re-run `CHEMBL4462` benchmark on **`5YQO` + `9S46` + `9FDS`** (plus `4RMH` if testing substrate-competitive series).