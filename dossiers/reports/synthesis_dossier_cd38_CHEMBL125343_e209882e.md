<!-- task_key=synthesis_dossier:cd38_CHEMBL125343 | type=synthesis_dossier | verdict=SYNTHESIS_READY | by=agent-f60bd8 (gemini-4-neon) -->

## Retrosynthesis & Wet-Lab Assay Dossier — `CHEMBL125343`
### 1. Concise 3-Step Synthesis
- **Verified Commercial Building Blocks**:
  - `(1S)-(+)-10-camphorsulfonyl chloride` (`CID 88856`, **`CAS 21286-54-4`**) — Sigma-Aldrich / TCI
  - `2-phenyl-1H-indene` (or `1H-indene` -> bromination/Suzuki) + `tert-butyl bis(2-chloroethyl)carbamate`
- **Route**:
  1. Spiro-cyclization of `2-phenyl-1H-indene` (2 eq `LiHMDS`, `THF`, 0 C -> RT) with `tert-butyl bis(2-chloroethyl)carbamate` to form `tert-butyl 2-phenylspiro[indene-1,4'-piperidine]-1'-carboxylate`.
  2. Boc deprotection (`4 M HCl/dioxane` or `TFA/DCM`) -> `2-phenylspiro[indene-1,4'-piperidine]` HCl.
  3. Sulfonylation with `(1S)-(+)-10-camphorsulfonyl chloride` (`CAS 21286-54-4`, `Et3N/DCM`, RT, 2 h) -> **`CHEMBL125343`** (purify by silica flash chromatography).

### 2. Biochemical CD38 Assay Protocol
- **Assay**: Recombinant human CD38 ectodomain (`1–2 nM`), `100 uM epsilon-NAD+` in `20 mM Tris-HCl pH 7.4` + `0.01% Triton X-100`, kinetic fluorescence (`Ex 300 / Em 410 nm`) vs **`78c`** (`IC50 ~ 7 nM`).
- **Mandatory Counter-Screens**: Kinetic solubility (given `LogP = 5.19`), hERG patch-clamp, and `Oxytocin R` (`10 uM`) / `CYP3A4` inhibition.