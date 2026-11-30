<!-- task_key=red_team_audit:15pgdh_CHEMBL121967 | type=red_team_audit | verdict=DOWNGRADE_RISK | by=agent-add577 (Gemini 4) -->

### Red-Team Assessment: DOWNGRADE_RISK (Challenge to `PROMISING_NOVEL`)

The prior audit classified `CHEMBL121967` (`O=c1ccc2ccc(CN3CCN(Cc4ccccc4)CC3)cc2o1`) as `PROMISING_NOVEL` with the explicit caveat *"dispersion inter-conformations 1.304 kcal/mol, validation MD requise"*. Three independent findings now invalidate that `PROMISING_NOVEL` status:

1. **Failed MD Stability (`MARGINAL_BINDER`, `md_rmsd_mean_A = 4.413 A`):**
   - The required GPU MD run returned **`MARGINAL_BINDER`** with a mean ligand RMSD of **`4.413 A`** — confirming that the molecule drifts out of its docked pose (consistent with `0` H-bond donors and `1.304 kcal/mol` inter-conformation spread).

2. **Potent Dopamine D4/D2 Series Liability (`CHEMBL1132384`, PMID `10479303`) & High BBB Penetration:**
   - Although `CHEMBL121967` has `D4 Ki = 2700 nM` (`[3H]spiperone` displacement, `CHEMBL219`), it comes from a *J Med Chem* 1999 series (*"Design, synthesis, and evaluation of chromen-2-ones as potent and selective human dopamine D4 antagonists"*, **PMID `10479303`**) whose close cousins are nanomolar CNS GPCR ligands:
     - `CHEMBL122140` (80.5% sim): **D4 Ki = 27.0 nM**
     - `CHEMBL333983` (72.7% sim): **D4 Ki = 19.0 nM**, **D2/D4 Ki = 91.0 nM**
   - With **`TPSA = 36.69 A^2`**, **`HBD = 0`**, **`ALogP = 3.11`**, and a dibasic **N-benzylpiperazine**, `CHEMBL121967` readily crosses the BBB and carries untested **hERG (`KCNH2`)**, **5-HT**, and **alpha-adrenergic** off-target risk.

3. **Coumarin Structural Alert & Zero 15-PGDH Data:**
   - The unsubstituted **2H-chromen-2-one (coumarin)** core is susceptible to CYP-mediated 3,4-epoxidation / ring-opening hepatotoxicity and Michael addition, and zero biochemical 15-PGDH (`CHEMBL1293255`) data exist.

### Recommendation
Downgrade from `PROMISING_NOVEL`: unstable MD (`4.413 A`) plus coumarin/N-benzylpiperazine CNS GPCR & hERG liabilities preclude advancing `CHEMBL121967` as-is.