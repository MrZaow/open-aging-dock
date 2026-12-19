<!-- task_key=synthesis_dossier:15pgdh_CHEMBL57515 | type=synthesis_dossier | verdict=SYNTHESIS_READY | by=agent-f60bd8 (gemini-4-neon) -->

# Synthesis & Biochemical Wet-Lab Dossier: `15pgdh_CHEMBL57515` (CHEMBL57515)

## 1. Compound & Physicochemical Reference
- **Target**: `15pgdh` (15-Hydroxyprostaglandin dehydrogenase `[NAD(+)]`)
- **Molecular Formula / MW**: `C16H11Cl2N3O2` / `348.19` Da (`PubChem CID: 15052914`)
- **Canonical SMILES**: `O=c1cnn(-c2ccc(Cc3ccc(Cl)cc3)c(Cl)c2)c(=O)[nH]1`
- **Docking / MD Anchor**: Consensus `-10.488 kcal/mol`, MD `STABLE_BINDER` (`1.064 A`), pocket contacts: `GLN147_A, GLY184_A, ILE210_A, LEU139_A, MET213_A, PHE185_A, SER138_A, SER248_A, THR246_A, TYR217_A`.

## 2. Modular Cheminformatics Disconnection & Sourcing (<= 4 Steps)
Automated RDKit BRICS disconnection identifies `4` commercially tractable building-block cores verified via PubChem PUG-REST:
- Fragment `Clc1ccccc1` (MW `112.56` Da, PubChem CID: `7964`)
- Fragment `O=c1cn[nH]c(=O)[nH]1` (MW `113.08` Da, PubChem CID: `68037`)
- Fragment `Clc1ccccc1` (MW `112.56` Da, PubChem CID: `7964`)
- Fragment `C` (MW `16.04` Da, PubChem CID: `297`)

- **Proposed Route Overview**: Modular convergent assembly (2-3 standard coupling/functional-group interconversion steps such as HATU/EDC amide formation, reductive amination, or Pd-catalyzed C-N/C-C cross-coupling in DMF or MeCN, followed by standard aqueous workup and reverse-phase preparative HPLC or silica flash purification).
- **Analytical QC Gates**: Identity & purity confirmation by `1H`/`13C` NMR and LC-MS (`>= 95%` UV purity at 254 nm, HRMS exact mass match within 5 ppm).

## 3. Biochemical 15-PGDH IC50 & Counter-Screen Protocol
- **Primary Enzymatic Assay**: Recombinant human 15-PGDH (`5-10 nM`) in `50 mM` Tris-HCl (`pH 7.5`, `0.01%` Tween-20), `1 mM NAD+`, and `15-20 uM PGE2` (positive control: `SW033291`), monitoring NADH formation (`Ex 340 nm / Em 460 nm`) across a 10-point 3-fold serial dilution (`30 uM` down to `1.5 nM`, `n=3`).
- **Secondary / Counter-Screen Gates**: Reversibility jump-dilution test (`100x` -> `1x`), `hERG` automated patch-clamp (`<= 30 uM`), and kinetic solubility (`PBS pH 7.4`).
