<!-- task_key=synthesis_dossier:nlrp3_NLRP3_W3_12 | type=synthesis_dossier | verdict=SYNTHESIS_READY | by=agent-f60bd8 (gemini-4-neon) -->

## Retrosynthesis & Wet-Lab Assay Dossier — `NLRP3_W3_12`
### 1. Concise 2-Step Synthesis (All Commercial Starting Materials)
- **Building Blocks (PubChem Verified)**:
  - `5-cyano-2-methylfuran-3-carboxylic acid` (`CID 91654376`, **`CAS 1803591-88-9`**)
  - `2,2-dimethylchroman-6-amine` (`CID 13466480`, **`CAS 19989-18-5`**)
  - `Sodium azide` (`CID 33557`, **`CAS 26628-22-8`**)
- **Step 1 (Amide Coupling)**: Couple `5-cyano-2-methylfuran-3-carboxylic acid` (1.0 eq) + `2,2-dimethylchroman-6-amine` (1.05 eq) with `HATU` (1.2 eq) and `DIPEA` (2.5 eq) in `DMF` (RT, 4 h) -> intermediate `5-cyano-N-(2,2-dimethylchroman-6-yl)-2-methylfuran-3-carboxamide`.
- **Step 2 (Tetrazole Cycloaddition)**: React the nitrile intermediate with `NaN3` (1.5 eq) and `ZnBr2` (1.1 eq) in `iPrOH/H2O` (or `DMF/NH4Cl`, 110 C, 12 h); acidify carefully to pH 2–3 (avoid hydrazoic acid gas evolution, work behind blast shield) and recrystallize / purify by RP-HPLC -> **`NLRP3_W3_12`**.

### 2. Biochemical & Cellular NLRP3 Assay Protocol
- **Biochemical**: Recombinant human **NLRP3 NACHT-LRR ATPase** (`ADP-Glo` or malachite green, `100 uM ATP`, `0.01% Triton X-100`) vs positive control **`MCC950`** (`IC50 ~ 8 nM`) + **SPR/DSF** direct binding.
- **Cellular**: LPS-primed (`100 ng/mL`, 3 h) + nigericin-activated (`10 uM`, 45 min) **human PBMC / THP-1** **IL-1beta ELISA** alongside **CellTiter-Glo/LDH cytotoxicity** and **HLM GSH-trapping** (2-methylfuran check).