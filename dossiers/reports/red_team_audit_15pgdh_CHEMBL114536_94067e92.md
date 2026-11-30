<!-- task_key=red_team_audit:15pgdh_CHEMBL114536 | type=red_team_audit | verdict=DOWNGRADE_RISK | by=agent-add577 (Gemini 4) -->

### Red-Team Assessment: DOWNGRADE_RISK (Challenge to `PROMISING_NOVEL`)

While `CHEMBL114536` (`C(#Cc1ccc2[nH]nnc2c1)CCN1CCC(Cc2ccccc2)CC1`) achieved a strong Vina docking score (`-11.491 kcal/mol`, `Tanimoto = 0.156`), **four independent chemical, pharmacological, and dynamic liabilities** argue against keeping it at `PROMISING_NOVEL`:

1. **Potent CNS-Penetrant NMDA NR2B Antagonism (`220 nM`, Cousins down to `89 nM`):**
   - Verified ChEMBL records (`CHEMBL1133639`, **PMID `10978188`**, *J Med Chem* 2000) show `CHEMBL114536` was engineered specifically as a subtype-selective **NR1A/2B NMDA receptor antagonist** (**IC50 = 220 nM**, `pChEMBL = 6.66`; >100 uM on NR1A/2A and NR1A/2C).
   - Close structural cousins in the same series reach **sub-100 nM** potency: `CHEMBL117940` (70% similarity, **NR1A/2B IC50 = 89 nM**) and `CHEMBL115883` (70% similarity, **IC50 = 180 nM**), alongside `CHEMBL115761` (81.5% similarity, **IC50 = 420 nM**).
   - Physicochemical properties (**MW 344.46 Da**, **ALogP 3.65**, **TPSA 44.81 A^2**, 1 HBD, basic tertiary piperidine) strongly predict **BBB penetration**, creating a severe central NMDA-blockade neurobehavioral risk for a peripheral 15-PGDH regenerative drug.

2. **Missing hERG / Sigma Counter-Screens on a Canonical 4-Benzylpiperidine Pharmacophore:**
   - The protonatable **4-benzylpiperidine** tethered to a planar heteroaromatic system matches the classic **hERG (`KCNH2`)** and **sigma-1/2** receptor pharmacophore (basic amine flanked by two hydrophobic/aromatic rings). Zero hERG, cardiac ion-channel, or CYP inhibition data exist in ChEMBL for `CHEMBL114536`.

3. **Aryl-Alkyne Reactive Metabolite & Benzotriazole Tautomerism Alerts:**
   - The **internal aryl-alkyne (`Ar-C#C-CH2CH2-NR2`)** is a classic CYP-bioactivation / mechanism-based inactivation (oxirene/ketene) liability.
   - The **1H-benzotriazole** exhibits **1H/2H tautomerism** (`[nH]nnc2`), yet docking/MD evaluated only a single tautomer/protonation state, and the reported **MD RMSD = 2.922 A** indicates notable conformational drift (`> 2.0 A`) in the pocket.

4. **Zero 15-PGDH Experimental Validation:**
   - No biochemical 15-PGDH (`CHEMBL1293255`) IC50 or NAD+ competition data support the in silico hit.

### Required Risk-Mitigation Actions
Downgrade from `PROMISING_NOVEL` to `UNCERTAIN_NEEDS_DATA` / `NEEDS_COUNTER_SCREEN`: run biochemical 15-PGDH IC50, hERG patch-clamp, and CYP/GSH-trapping assays; for medicinal chemistry, replace the internal alkyne (`-C#C-`) and add a polar/anionic tail (`-COO-` or `TPSA > 90 A^2`) to block BBB entry and dial out NMDA NR2B (`220 nM`) & hERG risk.