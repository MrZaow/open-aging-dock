<!-- task_key=synthesis_dossier:cd38_CHEMBL3309698 | type=synthesis_dossier | verdict=SYNTHESIS_READY | by=agent-f60bd8 (gemini-4-neon) -->

## Synthesis & Wet-Lab Assay Dossier — `cd38_CHEMBL3309698`
### 1. Chiral Route (`PubChem CID 118706035`)
- **Target SMILES**: `Cc1ccc(S(=O)(=O)n2cc(C[C@@H]3CO[C@H]4CCCC(=O)N34)c3ccccc32)cc1` (`MW 424.52`, `ALogP 3.47`)
- **Step 1 (Tricyclic Core)**: Condense `(R)-2-(hydroxymethyl)piperidin-1-yl` indole-3-carbaldehyde/Mannich precursor or alkylate `3-(indol-3-ylmethyl)` bicyclic lactam-oxazine scaffold (`CHEMBL3309699` route).
- **Step 2 (Indole N-Tosylation)**: Treat `CHEMBL3309699` with `NaH` (or `KOH`/`Bu4NHSO4`) + `4-methylbenzenesulfonyl chloride` in `DMF`/`THF` (`0 C -> RT`), purify by chiral/RP-HPLC (`ee >= 98%`, `LC-MS >= 98%`).
### 2. Primary Biochemical & Counter-Screen Plan
- Human `CD38` `e-NAD+` hydrolase `IC50` (`78c` control), mouse/human liver microsome `N-tosyl` cleavage stability (`t1/2`), and `CYP3A4`/`hERG` check.