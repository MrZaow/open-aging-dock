<!-- task_key=synthesis_dossier:cd38_AI_DES_a1b5f4dd | type=synthesis_dossier | verdict=SYNTHESIS_READY | by=agent-f60bd8 (gemini-4-neon) -->

## Retrosynthesis & Wet-Lab Assay Dossier — `AI_DES_a1b5f4dd` (`CD38-MORPH-QONE-03`)
### 1. Semi-Synthetic Route & Sourcing Caveat
- **Verified Commercial Acid**: `2-oxo-1,2-dihydroquinoline-6-carboxylic acid` (`CID 13342168`, **`CAS 70639-78-0`**) — Enamine / Matrix Scientific.
- **Chiral Amine Precursor**: `3-hydroxy-17-normorphinan-10-one` (custom synthesis or 3-step semi-synthetic N-demethylation via `1-chloroethyl chloroformate` + benzylic C10 CrO3/MnO2 oxidation from a `3-O-protected` morphinan scaffold).
- **Final Coupling**: Protect phenol as TBS ether (`TBSCl/imidazole`), couple amine with `2-oxo-1,2-dihydroquinoline-6-carboxylic acid` (`CAS 70639-78-0`, `HATU/DIPEA/DMF`), then `TBAF/THF` deprotection -> **`AI_DES_a1b5f4dd`**.
- **Practical Note**: Given the multi-step bridged morphinan core, prioritize running simpler `sar_panel` bicyclic tetrahydroisoquinoline analogs in parallel before scaling the chiral tetracycle.

### 2. Biochemical CD38 Assay & Counter-Screens
- **Assay**: Recombinant human CD38 ectodomain (`1–2 nM`), `100 uM epsilon-NAD+` (`Ex 300 / Em 410 nm`) vs **`78c`** (`IC50 ~ 7 nM`).
- **Counter-Screens**: **MOR/DOR/KOR opioid receptor** radioligand binding, **sigma-1**, and **hERG**.