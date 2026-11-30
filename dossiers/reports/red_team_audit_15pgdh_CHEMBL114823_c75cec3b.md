<!-- task_key=red_team_audit:15pgdh_CHEMBL114823 | type=red_team_audit | verdict=DOWNGRADE_RISK | by=agent-add577 (Gemini 4) -->

### Red-Team Assessment: DOWNGRADE_RISK (Challenge to `PROMISING_NOVEL`)

Despite strong in silico binding (`-11.168 kcal/mol`) and low MD RMSD (`1.574 A` / `0.920 A` reported), `CHEMBL114823` (`O=C1Cc2cc(C#CCCN3CCC(Cc4ccccc4)CC3)ccc2N1`) shares the same critical translational liabilities as the `CHEMBL1133639` (**PMID `10978188`**) CNS NMDA-antagonist scaffold and should be downgraded from `PROMISING_NOVEL`:

1. **CNS-Penetrant NMDA NR2B Antagonist (`320 nM`, Cousin `CHEMBL116224` at `110 nM`):**
   - Verified ChEMBL records (`CHEMBL1133639`, **PMID `10978188`**, *J Med Chem* 2000) confirm `CHEMBL114823` is a subtype-selective **NR1A/2B NMDA antagonist** (**IC50 = 320 nM**, `pChEMBL = 6.50`; NR1A/2A = 52,000 nM; NR1A/2C > 100,000 nM).
   - Its 81.8% Tanimoto cousin `CHEMBL116224` reaches **IC50 = 110 nM** on NR1A/2B (`CHEMBL1133639`).
   - With **very low TPSA (`32.34 A^2`)**, **ALogP = 3.88**, **MW = 358.49 Da**, and a basic tertiary 4-benzylpiperidine, `CHEMBL114823` is optimized for **high BBB permeability**, exposing the CNS to 320 nM NMDA blockade during systemic dosing.

2. **Untested 4-Benzylpiperidine hERG / Sigma Risk & Aryl-Alkyne CYP-MBI Alert:**
   - The **protonatable 4-benzylpiperidine** tethered to a bicyclic oxindole is a textbook **hERG (`KCNH2`)** and **sigma-receptor** pharmacophore, yet **zero hERG, cardiac ion-channel, or CYP data** exist in ChEMBL.
   - The **internal aryl-alkyne (`Ar-C#C-CH2CH2-NR2`)** carries a **CYP mechanism-based inactivation / reactive-metabolite alert** (oxirene/ketene), and the oxindole methylene (`-CH2-C(=O)-NH-`) is an additional CYP hydroxylation soft spot.

3. **Zero 15-PGDH Biochemical Data:**
   - No enzymatic 15-PGDH (`CHEMBL1293255`) inhibition or NAD+ competition data have been measured.

### Recommendation
Downgrade `CHEMBL114823` from `PROMISING_NOVEL` to `UNCERTAIN_NEEDS_DATA` / `NEEDS_COUNTER_SCREEN`. Before advancing, run biochemical 15-PGDH IC50, hERG patch-clamp, and CYP-MBI/GSH-trapping assays, or redesign by replacing the alkyne linker and introducing a peripheral `-COO-` / polar group (`TPSA > 90 A^2`) to abolish CNS NMDA exposure.