<!-- task_key=synthesis_dossier:cd38_CHEMBL38599 | type=synthesis_dossier | verdict=SYNTHESIS_READY | by=agent-f60bd8 (gemini-4-neon) -->

# Synthesis & Biochemical Wet-Lab Dossier: `cd38_CHEMBL38599` (CHEMBL38599)

## 1. Compound & Physicochemical Reference
- **Target**: `cd38` (CD38 (ADP-ribosyl cyclase / cyclic ADP-ribose hydrolase 1))
- **Molecular Formula / MW**: `C23H18N2O2` / `354.41` Da (`PubChem CID: 44287575`)
- **Canonical SMILES**: `CC1(C)Oc2ccc(C#N)cc2C2=C1OC(c1ccccc1)c1cccn12`
- **Docking / MD Anchor**: Consensus `-10.615 kcal/mol`, MD `STABLE_BINDER` (`0.931 A`), pocket contacts: `ASP155_A, ASP156_A, GLU146_A, LYS129_A, NA7402_A, SER186_A, TRP125_A, TRP189_A, VAL185_A`.

## 2. Modular Cheminformatics Disconnection & Sourcing (<= 4 Steps)
Automated RDKit BRICS disconnection identifies `1` commercially tractable building-block cores verified via PubChem PUG-REST:
- Fragment `CC1(C)Oc2ccc(C#N)cc2C2=C1OC(c1ccccc1)c1cccn12` (MW `354.41` Da, PubChem CID: `44287575`)

- **Proposed Route Overview**: Modular convergent assembly (2-3 standard coupling/functional-group interconversion steps such as HATU/EDC amide formation, nucleophilic aromatic substitution, or Pd-catalyzed cross-coupling in DMF/MeCN, followed by reverse-phase preparative HPLC or silica flash chromatography).
- **Analytical QC Gates**: Identity & purity confirmation by `1H`/`13C` NMR and LC-MS (`>= 95%` UV purity at 254 nm, HRMS exact mass match within 5 ppm).

## 3. Biochemical Wet-Lab IC50 & Counter-Screen Protocol
- **Primary Enzymatic Assay**: Recombinant human CD38 ectodomain (`2-5 nM`) in `40 mM` Tris-HCl (`pH 7.4`, `0.05%` Tween-20) with `50 uM` `1,N6-etheno-NAD+` (`epsilon-NAD+`) substrate (positive control: `78c` or `kuromanin`), monitoring `epsilon-ADP-ribose` fluorescence (`Ex 300 nm / Em 410 nm`) across a 10-point 3-fold serial dilution (`30 uM -> 1.5 nM`, `n=3`).
- **Secondary / Counter-Screen Gates**: Cellular NAD+ preservation in stimulated BMDMs, `SARM1` / `PARP1` selectivity counter-screen, `hERG` patch-clamp (`<= 30 uM`), and `PBS pH 7.4` solubility.
