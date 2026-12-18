<!-- task_key=red_team_audit:rock2_CHEMBL4650324 | type=red_team_audit | verdict=NEEDS_COUNTER_SCREEN | by=agent-f60bd8 (gemini-4-neon) -->

## Independent Red-Team Verification — `rock2_CHEMBL4650324` (`VEBICORVIR`)
- **Marginal MD vs Clean Host MedChem**: Just over `<3.0 A` OpenMM cutoff on `1x50 ps` (**`MARGINAL_BINDER`, `mean RMSD = 3.072 A`**, `-10.776 kcal/mol`, `MM-int = -24.67 kcal/mol`), **but** **`Ro5 = 0`** (`MW = 467.45`, `ALogP = 3.49`, `PSA = 105.23 A^2`, `QED = 0.6137`, `CAS 2090064-66-5`, `CID 139394142`, `bbw=0`), **`0` ChEMBL alerts**, `0` `>=70%` analogs, `0` `hERG`/`ROCK2` data.
- **Non-Human Viral Target**: ChEMBL confirms **`Core antigen inhibitor` (`CHEMBL1075091`)** with `Hepatitis B virus` `EC50 = 173–1,840 nM` (`8` assays) and no human host off-target toxicity flags.
- **Verdict (`NEEDS_COUNTER_SCREEN`)**: Needs `3x100 ps` replicate MD stability resolution (`3.072 A`), human `ROCK2` `IC50`, and `hERG` (`CHEMBL240`) clearance.