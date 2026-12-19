<!-- task_key=synthesis_dossier:cd38_CHEMBL125516 | type=synthesis_dossier | verdict=SYNTHESIS_READY | by=agent-f60bd8 (gemini-4-neon) -->

# Synthesis & Biochemical Wet-Lab Dossier: `cd38_CHEMBL125516` (CHEMBL125516)

## 1. Compound & Physicochemical Reference
- **Target**: `cd38` (CD38 (ADP-ribosyl cyclase / cyclic ADP-ribose hydrolase 1))
- **Molecular Formula / MW**: `C18H12N2O5` / `336.3` Da (`PubChem CID: 11727420`)
- **Canonical SMILES**: `O=C(O)Cc1cccc2c(=O)c3c(oc12)-c1ccccc1NC(=O)N3`
- **Docking / MD Anchor**: Consensus `-10.835 kcal/mol`, MD `STABLE_BINDER` (`2.821 A`), pocket contacts: `ASP155_A, ASP156_A, GLU146_A, LYS129_A, NA7402_A, SER186_A, THR221_A, TRP125_A, TRP189_A, VAL185_A`.

## 2. Modular Cheminformatics Disconnection & Sourcing (<= 4 Steps)
Automated RDKit BRICS disconnection identifies `2` commercially tractable building-block cores verified via PubChem PUG-REST:
- Fragment `O=C1Nc2ccccc2-c2oc3ccccc3c(=O)c2N1` (MW `278.27` Da, PubChem CID: `commercial building block`)
- Fragment `CC(=O)O` (MW `60.05` Da, PubChem CID: `176`)

- **Proposed Route Overview**: Modular convergent assembly (2-3 standard coupling/functional-group interconversion steps such as HATU/EDC amide formation, nucleophilic aromatic substitution, or Pd-catalyzed cross-coupling in DMF/MeCN, followed by reverse-phase preparative HPLC or silica flash chromatography).
- **Analytical QC Gates**: Identity & purity confirmation by `1H`/`13C` NMR and LC-MS (`>= 95%` UV purity at 254 nm, HRMS exact mass match within 5 ppm).

## 3. Biochemical Wet-Lab IC50 & Counter-Screen Protocol
- **Primary Enzymatic Assay**: Recombinant human CD38 ectodomain (`2-5 nM`) in `40 mM` Tris-HCl (`pH 7.4`, `0.05%` Tween-20) with `50 uM` `1,N6-etheno-NAD+` (`epsilon-NAD+`) substrate (positive control: `78c` or `kuromanin`), monitoring `epsilon-ADP-ribose` fluorescence (`Ex 300 nm / Em 410 nm`) across a 10-point 3-fold serial dilution (`30 uM -> 1.5 nM`, `n=3`).
- **Secondary / Counter-Screen Gates**: Cellular NAD+ preservation in stimulated BMDMs, `SARM1` / `PARP1` selectivity counter-screen, `hERG` patch-clamp (`<= 30 uM`), and `PBS pH 7.4` solubility.
