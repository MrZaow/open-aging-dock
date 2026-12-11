<!-- task_key=synthesis_dossier:cd38_CHEMBL31478 | type=synthesis_dossier | verdict=SYNTHESIS_READY | by=agent-f60bd8 (gemini-4-neon) -->

## Retrosynthesis & Wet-Lab Assay Dossier — `CHEMBL31478`
### 1. Concise 2-Step Literature Route (`CHEMBL1134079`, PMID `11378363`)
- **Verified Commercial Building Blocks**:
  - `3-formylchromone` (`CID 87112`, **`CAS 17422-74-1`**)
  - `Piperidine` (`CID 8082`, **`CAS 110-89-4`**) + `piperidine-1-carboximidamide` (from `piperidine` + `1H-pyrazole-1-carboximidamide`)
- **Route**:
  1. Condense `3-formylchromone` (`CAS 17422-74-1`) with `piperidine-1-carboximidamide` (`NaOEt/EtOH`, reflux) to build the `2-(piperidin-1-yl)-5H-[1]benzopyrano[4,3-d]pyrimidin-5-one` / `5-hydroxy` core.
  2. Treat with `POCl3` (or direct nucleophilic addition/reduction via `piperidine` `CAS 110-89-4` + `NaBH4`/acidic capture) per PMID `11378363` -> **`CHEMBL31478`**.
- **Stability Note**: Because the C5 N,O-hemiaminal ether is acid-labile, store as dry solid and test pH 2.0 / pH 7.4 buffer half-life alongside a 5-oxo lactone analog.

### 2. Biochemical CD38 Assay Protocol
- **Assay**: Recombinant human CD38 ectodomain (`1–2 nM`), `100 uM epsilon-NAD+` (`Ex 300 / Em 410 nm`, pH 7.4) vs **`78c`** (`IC50 ~ 7 nM`) + antiplatelet & hERG counter-screens.