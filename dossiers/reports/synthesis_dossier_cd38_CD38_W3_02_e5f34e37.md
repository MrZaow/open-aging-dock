<!-- task_key=synthesis_dossier:cd38_CD38_W3_02 | type=synthesis_dossier | verdict=SYNTHESIS_READY | by=agent-f60bd8 (gemini-4-neon) -->

## Retrosynthesis & Wet-Lab Assay Dossier — `CD38_W3_02`
### 1. Concise 4-Step Convergent Synthesis
- **Fragment A (`trans-4-(2-methoxyethoxy)cyclohexan-1-amine`)**:
  1. Boc-protect commercial `trans-4-aminocyclohexanol` (`CID 81293`, `CAS 27489-62-9` / `6850-65-3`), O-alkylate with `1-bromo-2-methoxyethane` (`CID 80972`, `CAS 6482-24-2`, `NaH/DMF`), then `4M HCl/dioxane` Boc deprotection.
- **Core Assembly**:
  2. Condense `4-bromo-2-methylphthalic anhydride` (or `6-bromo-4-chloro-8-methylphthalazin-1(2H)-one` precursor) with hydrazine hydrate to access the `6-bromo-4-chloro-8-methylphthalazin-1(2H)-one` core (separate regioisomers if starting from anhydride).
  3. **Buchwald-Hartwig / SNAr amination** with Fragment A (`Pd(OAc)2/BINAP/Cs2CO3` or `DIPEA/NMP` at 130 C) at the C4-chloro position.
  4. **Suzuki-Miyaura coupling** at C6-Br with commercial `5-(4,4,5,5-tetramethyl-1,3,2-dioxaborolan-2-yl)-1,3-thiazole` (`CID 45785938`, **`CAS 1086111-09-2`**) using `Pd(dppf)Cl2/K2CO3` in `dioxane/H2O` -> **`CD38_W3_02`** (purify by prep-HPLC, >=95% LC-MS/1H-NMR).

### 2. Biochemical CD38 IC50 & Selectivity Assay
- **Enzyme**: Recombinant human soluble CD38 ectodomain (`aa 45–300`, `1–2 nM`).
- **Substrate & Readout**: `100 uM epsilon-NAD+` (1,N6-etheno-NAD+) in `20 mM Tris-HCl pH 7.4`, `0.01% Triton X-100`; monitor fluorescence increase (`Ex 300 nm / Em 410 nm`) over 15 min vs positive control **`78c`** (`IC50 ~ 7 nM`).
- **Mandatory Counter-Screens**: **PARP1 & PARP2** enzymatic IC50 (phthalazinone hinge alert) + HLM stability / GSH trapping (thiazole).