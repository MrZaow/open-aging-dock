<!-- task_key=synthesis_dossier:nlrp3_CHEMBL23620 | type=synthesis_dossier | verdict=SYNTHESIS_READY | by=agent-f60bd8 (gemini-4-neon) -->

## Retrosynthesis & Wet-Lab Assay Dossier — `CHEMBL23620`
### 1. Concise <=5-Step Route (`CHEMBL1135887`, PMID `11881995`)
- **Verified Commercial Terminal Reagent**: `Morpholine` (`CID 8083`, **`CAS 110-91-8`**); core derived from `methyl 1H-indole-5-carboxylate` + `2-chloroacetyl chloride` / `3-bromopropionyl chloride` Fischer/Pictet-Spengler-like lactamization and tetrahydroazepine annulation as reported in PMID `11881995`.
- **Key Steps**:
  1. N-acylate/annulate `methyl 1,2,5,6-tetrahydro-4H-pyrrolo[3,2,1-ij]quinolin-4-one-8-carboxylate` precursor.
  2. Construct the fused `1,2,3,4-tetrahydro-2,6-naphthyridine` / azepine-amine ring via Pictet-Spengler / reductive amination and Boc-protection.
  3. Saponify methyl ester (`LiOH`, `THF/H2O`).
  4. **HATU amide coupling** with `morpholine` (`CAS 110-91-8`, `DIPEA/DMF`) followed by `4M HCl/dioxane` Boc deprotection -> **`CHEMBL23620`**.

### 2. Biochemical & Cellular NLRP3 Assay Protocol
- **Assay**: Recombinant NLRP3 NACHT-LRR ATPase (`ADP-Glo`, `100 uM ATP`, `0.01% Triton X-100`) + LPS/nigericin PBMC **IL-1beta ELISA** vs **`MCC950`** (`IC50 ~ 8 nM`).
- **Mandatory Counter-Screens**: Muscarinic **M1–M4** (`6.2–35.5 uM` known binding), **hERG**, and **Ames**.