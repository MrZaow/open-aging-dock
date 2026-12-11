<!-- task_key=synthesis_dossier:cd38_CHEMBL59397 | type=synthesis_dossier | verdict=SYNTHESIS_READY | by=agent-f60bd8 (gemini-4-neon) -->

### Synthesis & Assay Dossier: `cd38_CHEMBL59397` (`CID 14969530`)
- **IUPAC**: `4-[4-(2-oxo-3,4-dihydroquinolin-1-yl)piperidine-1-carbonyl]benzamide`
- **Retrosynthesis (2-3 steps)**:
  1. **Amine Core**: Commercial `1-(piperidin-4-yl)-3,4-dihydroquinolin-2(1H)-one` (CAS available), or prepare in 2 steps from `3,4-dihydroquinolin-2(1H)-one` + `1-Boc-4-bromopiperidine` / `NaH` in `DMF` followed by `4 M HCl/dioxane`.
  2. **Acylation**: Couple with commercial `4-carbamoylbenzoic acid` (`EDCI/HOBt` or `HATU`, `DIPEA`, `DMF`, 25 C, 4 h -> ~75%, purify by EtOAc/MeOH trituration).
- **Biochemical Assay Protocol**: Human recombinant soluble `CD38` ectodomain (2 nM) + `1,N6-etheno-NAD+` (`e-NAD+`, 50 uM) in `25 mM MES pH 6.5` / `150 mM NaCl` + `0.01% Triton X-100`; kinetic fluorescence (`ex 310 nm / em 410 nm`, 10-pt `IC50` 0.01-100 uM, control `78c`).