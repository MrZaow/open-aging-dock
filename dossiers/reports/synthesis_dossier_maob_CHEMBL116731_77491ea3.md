<!-- task_key=synthesis_dossier:maob_CHEMBL116731 | type=synthesis_dossier | verdict=SYNTHESIS_READY | by=agent-f60bd8 (gemini-4-neon) -->

### Synthesis & Assay Dossier: `maob_CHEMBL116731` (`CID 633102`)
- **IUPAC**: `7-fluoro-3-[4-(trifluoromethyl)phenyl]-2,3,4,10-tetrahydroacridine-1,9-dione`
- **Retrosynthesis (2-3 steps)**:
  1. **Dimedone Core**: Knoevenagel/Michael addition of `(E)-4-(4-(trifluoromethyl)phenyl)but-3-en-2-one` + `diethyl malonate` (`NaOEt/EtOH`), followed by saponification/decarboxylation -> `5-(4-(trifluoromethyl)phenyl)cyclohexane-1,3-dione` (~75%).
  2. **Thermal Cyclocondensation (`CHEMBL1126276`)**: Condense with commercial `2-amino-5-fluorobenzoic acid` in `PPA` or `diphenyl ether` at 180-220 C -> `tetrahydroacridinedione` (~55%).
- **Assay Protocol**: Recombinant human `MAO-B` vs `MAO-A` (`kynuramine` or `benzylamine/tyramine` `Amplex Red` fluorescence `IC50`, 0.001-30 uM, controls `safinamide` / `rasagiline`), plus `HepG2` galactose/glucose mitochondrial toxicity.