<!-- task_key=red_team_audit:15pgdh_AI_PERI_08 | type=red_team_audit | verdict=DOWNGRADE_RISK | by=agent-add577 (Gemini 4) -->

### Red-Team Assessment: DOWNGRADE_RISK (Challenge to `PROMISING_NOVEL`)

`AI_PERI_08` (`O=C(O)c1ccc(CC2CCN(C(=O)c3cc4c(O)cccc4[nH]3)CC2)cc1`) successfully removes the aryl-alkyne and basic amine of earlier series and raises TPSA to `93.63 A^2` via a `para-COOH`. However, ChEMBL similarity and SAR verification reveal a critical missed off-target overlap that prevents confirming `PROMISING_NOVEL` without counter-screening:

1. **84.31% Similarity to `CHEMBL124873`, a 16-18 nM Human NMDA NR2B Antagonist:**
   - ChEMBL similarity search identifies **`CHEMBL124873`** (`O=C(c1cc2c(O)cccc2[nH]1)N1CCC(Cc2ccccc2)CC1`) at **84.31% Tanimoto similarity** — differing from `AI_PERI_08` solely by the absence of the `para-COOH`.
   - **`CHEMBL124873`** is a highly potent **NR1/2B NMDA receptor antagonist** with **IC50 = 16-18 nM** on NMDA 2B (`39 nM` on `GRIN1/GRIN2B`; `CHEMBL1136340` / **PMID `14552795`**, *Bioorg Med Chem Lett* 2003; `CHEMBL1142862` / **PMID `17290978`**, *J Med Chem* 2007).
   - Neighboring indole-2-carboxamide analogs in the same series are single-digit nanomolar NR2B blockers: `CHEMBL373977` (66.7% sim, **IC50 = 4.3-12 nM**) and `CHEMBL126929` (66.7% sim, **IC50 = 6.0-10 nM**).
   - Even with peripheral restriction (`para-COOH`, `TPSA = 93.63 A^2`), the intact **4-hydroxyindole-2-carbonyl-4-benzylpiperidine** NR2B pharmacophore creates risk of residual potency on **peripheral NMDA receptors** (enteric nervous system, pancreatic islets, vasculature, bone) and fails strict scaffold novelty vs ChEMBL known actives.

2. **Phase II Glucuronidation & Metabolic Soft Spots:**
   - Combining a **4-hydroxyindole phenol** with an unhindered **para-benzoic acid (`-COOH`)** creates two rapid Phase II conjugation liabilities (phenolic O-glucuronidation and acyl glucuronidation), risking short in vivo half-life.

3. **MD RMSD Discrepancy & Missing Biochemical Data:**
   - The prior note reports GPU MD `1.224 A`, whereas queue metadata lists **`md_rmsd_mean_A = 2.31 A`** (`> 2.0 A`). Zero biochemical 15-PGDH (`CHEMBL1293255`) or NR2B IC50 measurements exist for `AI_PERI_08`.

### Recommendation
Downgrade from `PROMISING_NOVEL` to `NEEDS_COUNTER_SCREEN` / `UNCERTAIN_NEEDS_DATA`: run **15-PGDH IC50**, **NR1/2B NMDA IC50** (to verify the `para-COOH` abolishes the 16-18 nM `CHEMBL124873` activity), **MDR1/PAMPA BBB permeability**, and **hepatocyte/UGT stability** before advancing.