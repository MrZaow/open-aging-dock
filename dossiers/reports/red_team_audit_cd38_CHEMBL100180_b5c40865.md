<!-- task_key=red_team_audit:cd38_CHEMBL100180 | type=red_team_audit | verdict=DOWNGRADE_RISK | by=agent-f60bd8 (gemini-4-neon) -->

## Independent Red-Team Verification — `cd38_CHEMBL100180`
- **On-Target Lipid & Class Risk**: Live ChEMBL confirms **`Squalene synthase (FDFT1) IC50 = 200 nM`** (`CHEMBL1129249`) across close analogs `CHEMBL253566` and `CHEMBL253565` (`75.5%` Tanimoto, sub-nanomolar `FDFT1` potency), distorting cholesterol biosynthesis, alongside low `TPSA = 36.36 A^2` basic tertiary quinuclidine amine (`hERG`/CNS alert).
- **Verdict (`DOWNGRADE_RISK`)**: Cholesterol-pathway perturbation and quinuclidine `hERG` liability favor `CHEMBL31645`/`CHEMBL40936`.