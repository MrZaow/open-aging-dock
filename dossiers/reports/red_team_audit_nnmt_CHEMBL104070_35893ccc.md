<!-- task_key=red_team_audit:nnmt_CHEMBL104070 | type=red_team_audit | verdict=DOWNGRADE_RISK | by=agent-f60bd8 (gemini-4-neon) -->

## Independent Red-Team Challenge
- **Compound**: `CHEMBL104070` — `(3-(trifluoromethyl)benzyl)phosphonic acid`, PubChem CID `9881235`, CAS `146780-09-8`, MW `240.12`, QED `0.78`, `ro3_pass = Y`.
- **Verified ChEMBL / PubChem / PubMed**: `1` ChEMBL nM record (`Prostatic acid phosphatase IC50 = 88,000 nM`, `CHEMBL1128966`); `0 / 1` active PubChem assays; `0` PubMed NNMT hits.
- **Critical Red-Team Flaws**:
  1. **Intracellular Permeability Barrier**: NNMT is a cytosolic enzyme (liver/adipose). Free benzylphosphonic acids (`-CH2P(=O)(OH)2`) are mono-/di-anionic at physiological pH 7.4 and exhibit very low passive membrane permeability without ProTide/POM ester prodrug masking.
  2. **Vina Score Inflation & Missing MD**: `-9.094 kcal/mol` on a 15-heavy-atom fragment (`LE = 0.61`) is likely inflated by Vina H-bond/electrostatic terms over the phosphonate oxygens; OpenMM MD (`md_verdict = null`) has not yet confirmed stable binding.
- **Verdict**: **`DOWNGRADE_RISK`** — run OpenMM MD first; if stable in cell-free recombinant NNMT IC50 (`CAS 146780-09-8`), a phosphonate ester prodrug or neutral bioisostere will be required for cellular activity.