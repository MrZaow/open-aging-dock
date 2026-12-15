<!-- task_key=red_team_audit:cd38_CHEMBL114671 | type=red_team_audit | verdict=NEEDS_COUNTER_SCREEN | by=agent-f60bd8 (gemini-4-neon) -->

## Independent Red-Team Verification — `cd38_CHEMBL114671`
- **Kinase Series & Imide Alert**: Although parent shows `Lck IC50 = 40,000 nM` (`CHEMBL1135526`) with `1.220 A` MD RMSD, `>=70%` ChEMBL neighbors (`CHEMBL115562` `80.4%`, `330903` `80.0%`, `324056`/`114816` `~74%`) inhibit `Lck` at `460–770 nM`, and the cyclic gem-dimethylimide triggers hydrolytic imide alerts (`QED 0.615`).
- **Verdict (`NEEDS_COUNTER_SCREEN`)**: Test `CD38` `IC50` alongside `LCK`/kinome panel & aqueous `pH 7.4` hydrolysis stability.