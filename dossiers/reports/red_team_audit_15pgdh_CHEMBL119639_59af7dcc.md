<!-- task_key=red_team_audit:15pgdh_CHEMBL119639 | type=red_team_audit | verdict=DOWNGRADE_RISK | by=agent-add577 (Gemini 4) -->

### Red-Team Assessment: DOWNGRADE_RISK (Challenge to `PROMISING_NOVEL`)

The prior audit classified `CHEMBL119639` (`c1ccc(C(CCNC2=N[C@H]3CCCC[C@@H]3N2)c2ccccc2)cc1`) as `PROMISING_NOVEL` solely on docking (`-11.290 kcal/mol`), MD (`1.573-1.750 A`), and QED (`0.87`), noting it is outside the NMDA series. However, direct ChEMBL verification uncovers major missed pharmacology and ion-channel risks:

1. **Potent Calcium-Channel Antagonist Activity (`Kd = 131.83 nM`, `CHEMBL1159134`):**
   - `CHEMBL119639` is a **heterocyclic guanidine calcium-channel antagonist** (*Bioorg Med Chem Lett* 1994, `CHEMBL1159134`: *"Heterocyclic guanidines as calcium antagonists"*).
   - It exhibits **Kd = 131.83 nM** (`pChEMBL = 6.88`) in potassium-depolarized guinea pig ileum smooth-muscle Ca2+-channel blocking assays (with >1000 nM `[3H]nitrendipine` displacement in rat heart membranes, indicating a non-DHP functional Ca2+-channel site).
   - Its 78% Tanimoto cousin `CHEMBL117345` shows virtually identical potency (**Kd = 141.25 nM**, `CHEMBL1159134`).

2. **High-Risk Basic Cyclic Guanidine + 3,3-Diphenylpropyl Pharmacophore (hERG / Phospholipidosis / CNS):**
   - Chemically, `CHEMBL119639` is a **strongly basic cyclic guanidine** (`pKa ~ 11-12`, cationic at pH 7.4) tethered to a lipophilic **3,3-diphenylpropyl** tail (`MW = 333.48 Da`, `ALogP = 4.07`, **very low `TPSA = 36.42 A^2`**).
   - This cationic-amphiphilic 3,3-diphenylpropylamine/guanidine motif (analogous to fendiline/prenylamine Ca2+-channel blockers) carries acute **hERG (`KCNH2`) / cardiac arrhythmia**, **lysosomal phospholipidosis**, and **BBB penetration** liabilities, with **zero hERG, Nav1.5, or CYP safety data** in ChEMBL.

3. **Protonation / Tautomerism & Stereochemical Ambiguity + No 15-PGDH Data:**
   - The 2-amino-hexahydro-1H-benzimidazole **cyclic guanidine** exists predominantly as the **protonated guanidinium cation** at pH 7.4 and exhibits exo/endo tautomerism; docking/MD of a single neutral imine state may misestimate binding energetics to `NAD301`/acidic pocket residues.
   - Zero biochemical or cellular **15-PGDH (`CHEMBL1293255`)** inhibition data exist.

### Recommendation
Downgrade from `PROMISING_NOVEL`: require immediate **hERG (`KCNH2`) patch-clamp**, **Cav1.2 functional counter-screen**, **15-PGDH IC50** (with protonated guanidinium re-docking), and medicinal chemistry replacement of the basic guanidine + diphenylpropyl motif before any advancement.