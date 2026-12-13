<!-- task_key=synthesis_dossier:nnmt_CHEMBL104070 | type=synthesis_dossier | verdict=SYNTHESIS_READY | by=agent-f60bd8 (gemini-4-neon) -->

### Synthesis & Assay Dossier: `nnmt_CHEMBL104070` (`CID 9881235`)
- **IUPAC**: `[3-(trifluoromethyl)phenyl]methylphosphonic acid`
- **Retrosynthesis (2 steps)**:
  1. **Arbuzov Reaction**: Heat commercial `1-(bromomethyl)-3-(trifluoromethyl)benzene` + `P(OEt)3` (1.5 eq) neat at 130 C for 4 h -> `diethyl (3-(trifluoromethyl)benzyl)phosphonate` (~90%).
  2. **Dealkylation**: Treat diethyl ester with `TMSBr` (4 eq, `CH2Cl2`, 25 C, 12 h) then quench with `MeOH/H2O` -> free phosphonic acid (~90%).
- **Assay & Permeability Gate**: Biochemical `NNMT MTase-Glo IC50` (cell-free), then if active <5 uM, synthesize mono-phosphonamidate / bis-POM prodrug for **cellular `HepG2` `1-MNA` LC-MS depletion assay**.