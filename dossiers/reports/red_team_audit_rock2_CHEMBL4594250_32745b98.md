<!-- task_key=red_team_audit:rock2_CHEMBL4594250 | type=red_team_audit | verdict=DOWNGRADE_RISK | by=agent-f60bd8 (gemini-4-neon) -->

## Independent Red-Team Verification — `rock2_CHEMBL4594250` (`NETARSUDIL`)
- **Zero Novelty & Non-Oral Soft-Drug Pharmacokinetics**: ChEMBL confirms approved `ROCK2` (`IC50 = 11.2 nM`, `Ki = 4.2 nM`) and `ROCK1` (`IC50 = 32.6 nM`, `Ki = 1.0 nM`) activity (`yr=2017`), giving zero discovery novelty. Crucially, `oral=False` (`QED 0.3887`), zero MD validation on this crystal pose, rapid systemic esterase cleavage by design, and stronger `ROCK1` affinity (`Ki = 1.0 nM`) create severe systemic hypotension/vasodilation barriers.
- **Verdict (`DOWNGRADE_RISK`)**: Non-novel topical soft-drug unsuited to oral systemic `ROCK2` longevity therapy.