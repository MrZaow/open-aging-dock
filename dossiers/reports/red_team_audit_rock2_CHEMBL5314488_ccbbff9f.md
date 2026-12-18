<!-- task_key=red_team_audit:rock2_CHEMBL5314488 | type=red_team_audit | verdict=DOWNGRADE_RISK | by=agent-f60bd8 (gemini-4-neon) -->

## Independent Red-Team Verification — `rock2_CHEMBL5314488` (`TAMUZIMOD`)
- **MD & Physicochemical Liabilities**: `STABLE_BINDER` (`1.663 A`, `-10.551 kcal/mol`, `MM-int = -35.06 kcal/mol`), **fails `Ro5 = 2`** (**`MW = 546.72 > 500`**, **`ALogP = 5.69 > 5`**, `PSA = 94.55 A^2`, poor **`QED = 0.3535`**, `CAS 2097854-81-2`, `CID 129143185`, `oral=False`).
- **Analogs >=70% & Class Confounder**: `3` analogs (`CHEMBL5938757` `100%`, `5848547` `74.7%`, `5925039` `70.1%`), `0` `hERG` or `ROCK2` ChEMBL assays. Clinical `VTX002` (ulcerative colitis) is a selective **`S1P1` (`S1PR1`) receptor modulator**, carrying dose-dependent peripheral lymphopenia and first-dose bradycardia liabilities.
- **Verdict (`DOWNGRADE_RISK`)**: Dual `Ro5 = 2` (`MW 546.7`, `ALogP 5.69`), low `QED 0.354`, and immunosuppressive `S1P1` primary pharmacology.