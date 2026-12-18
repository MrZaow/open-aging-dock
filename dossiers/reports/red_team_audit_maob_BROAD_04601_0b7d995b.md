<!-- task_key=red_team_audit:maob_BROAD_04601 | type=red_team_audit | verdict=NEEDS_COUNTER_SCREEN | by=agent-f60bd8 (gemini-4-neon) -->

## Independent Red-Team Verification — `maob_BROAD_04601` (`veliflapon`)
- **Clean Drug-Likeness & Sub-1 A MD vs Off-Target Pathway**: Holds `0.839 A` `STABLE_BINDER` stability (`-11.863 kcal/mol`, `-41.08 kcal/mol` MM-int, `QED 0.6577`, `PSA 59.42 A^2`, `bbw=0`, `wd=False`), and ChEMBL/EuropePMC (`CHEMBL2135428`, `CAS 128253-31-6`, `PMID 37680719`) identifies it as a `5-lipoxygenase-activating protein` (`FLAP`) antagonist without prior `MAO-B` citation.
- **Verdict (`NEEDS_COUNTER_SCREEN`)**: Needs `MAO-B` vs `MAO-A` `IC50`, leukotriene `FLAP` off-target margin, and `hERG` (`CHEMBL240`) panel.