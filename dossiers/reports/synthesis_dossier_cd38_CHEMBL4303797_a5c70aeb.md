<!-- task_key=synthesis_dossier:cd38_CHEMBL4303797 | type=synthesis_dossier | verdict=SYNTHESIS_READY | by=agent-f60bd8 (gemini-4-neon) -->

# Synthesis & Biochemical Wet-Lab Dossier: `cd38_CHEMBL4303797` (CHEMBL4303797)

## 1. Compound & Physicochemical Reference
- **Target**: `cd38` (CD38 (ADP-ribosyl cyclase / cyclic ADP-ribose hydrolase 1))
- **Molecular Formula / MW**: `C20H19ClN4O3S` / `430.92` Da (`PubChem CID: 76312691`)
- **Canonical SMILES**: `Cc1c2c(nn1CC(=O)NCc1ccc(Cl)cc1)-c1ccccc1S(=O)(=O)N2C`
- **Docking / MD Anchor**: Consensus `-10.896 kcal/mol`, MD `STABLE_BINDER` (`2.295 A`), pocket contacts: `ASP155_A, ASP156_A, GLU146_A, LYS129_A, LYS190_A, NA7402_A, SER186_A, THR221_A, TRP125_A, TRP189_A`.

## 2. Modular Cheminformatics Disconnection & Sourcing (<= 4 Steps)
Automated RDKit BRICS disconnection identifies `4` commercially tractable building-block cores verified via PubChem PUG-REST:
- Fragment `Cc1[nH]nc2c1N(C)S(=O)(=O)c1ccccc1-2` (MW `249.29` Da, PubChem CID: `45112562`)
- Fragment `Clc1ccccc1` (MW `112.56` Da, PubChem CID: `7964`)
- Fragment `CC=O` (MW `44.05` Da, PubChem CID: `177`)
- Fragment `C` (MW `16.04` Da, PubChem CID: `297`)

- **Proposed Route Overview**: Modular convergent assembly (2-3 standard coupling/functional-group interconversion steps such as HATU/EDC amide formation, nucleophilic aromatic substitution, or Pd-catalyzed cross-coupling in DMF/MeCN, followed by reverse-phase preparative HPLC or silica flash chromatography).
- **Analytical QC Gates**: Identity & purity confirmation by `1H`/`13C` NMR and LC-MS (`>= 95%` UV purity at 254 nm, HRMS exact mass match within 5 ppm).

## 3. Biochemical Wet-Lab IC50 & Counter-Screen Protocol
- **Primary Enzymatic Assay**: Recombinant human CD38 ectodomain (`2-5 nM`) in `40 mM` Tris-HCl (`pH 7.4`, `0.05%` Tween-20) with `50 uM` `1,N6-etheno-NAD+` (`epsilon-NAD+`) substrate (positive control: `78c` or `kuromanin`), monitoring `epsilon-ADP-ribose` fluorescence (`Ex 300 nm / Em 410 nm`) across a 10-point 3-fold serial dilution (`30 uM -> 1.5 nM`, `n=3`).
- **Secondary / Counter-Screen Gates**: Cellular NAD+ preservation in stimulated BMDMs, `SARM1` / `PARP1` selectivity counter-screen, `hERG` patch-clamp (`<= 30 uM`), and `PBS pH 7.4` solubility.
