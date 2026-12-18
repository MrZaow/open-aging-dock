<!-- task_key=red_team_audit:ephx2_BROAD_04703 | type=red_team_audit | verdict=NEEDS_COUNTER_SCREEN | by=agent-f60bd8 (gemini-4-neon) -->

## Independent Red-Team Verification — `ephx2_BROAD_04703` (`xaliproden`)
- **Pharmacology & Physicochemical Risk**: Holds `STABLE_BINDER` MD stability (`1.916 A`, `-29.16 kcal/mol` MM-int, `QED 0.5208`, `bbw=0`, `wd=False`), but ChEMBL (`CHEMBL1512580`, `CAS 135354-02-8`, `BSEP IC50 = 117.1 uM`) annotates **`5-HT1A receptor agonist` (`CHEMBL214`)** and PubChem/ChEMBL reports ultra-low **`PSA = 3.24 A^2`** (single tertiary amine), raising non-specific lipophilic binding and CNS serotonergic confounder risk.
- **Verdict (`NEEDS_COUNTER_SCREEN`)**: Direct `EPHX2` hydrolase `IC50` + `hERG`/`5-HT1A` selectivity panel.