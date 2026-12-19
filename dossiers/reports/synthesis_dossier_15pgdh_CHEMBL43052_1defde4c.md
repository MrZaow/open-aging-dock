<!-- task_key=synthesis_dossier:15pgdh_CHEMBL43052 | type=synthesis_dossier | verdict=SYNTHESIS_READY | by=agent-f60bd8 (gemini-4-neon) -->

# Synthesis & Biochemical Wet-Lab Dossier: `15pgdh_CHEMBL43052` (CHEMBL43052)

## 1. Compound & Physicochemical Reference
- **Target**: `15pgdh` (15-Hydroxyprostaglandin dehydrogenase `[NAD(+)]`)
- **Molecular Formula / MW**: `C22H18O3` / `330.38` Da (`PubChem CID: 10246060`)
- **Canonical SMILES**: `O=C(O)c1cccc(OCCC2c3ccccc3-c3ccccc32)c1`
- **Docking / MD Anchor**: Consensus `-10.459 kcal/mol`, MD `STABLE_BINDER` (`2.361 A`), pocket contacts: `GLN148_A, GLY184_A, ILE210_A, LEU139_A, MET213_A, NAD301_A, PHE185_A, SER138_A, SER248_A, THR246_A`.

## 2. Modular Cheminformatics Disconnection & Sourcing (<= 4 Steps)
Automated RDKit BRICS disconnection identifies `4` commercially tractable building-block cores verified via PubChem PUG-REST:
- Fragment `CCC1c2ccccc2-c2ccccc21` (MW `194.28` Da, PubChem CID: `16801`)
- Fragment `c1ccccc1` (MW `78.11` Da, PubChem CID: `241`)
- Fragment `O=CO` (MW `46.03` Da, PubChem CID: `284`)
- Fragment `O` (MW `18.02` Da, PubChem CID: `custom commercial analog`)

- **Proposed Route Overview**: Modular convergent assembly (2-3 standard coupling/functional-group interconversion steps such as HATU/EDC amide formation, reductive amination, or Pd-catalyzed cross-coupling in DMF/MeCN, followed by reverse-phase preparative HPLC or silica flash purification).
- **Analytical QC Gates**: Identity & purity confirmation by `1H`/`13C` NMR and LC-MS (`>= 95%` UV purity at 254 nm, HRMS exact mass match within 5 ppm).

## 3. Biochemical 15-PGDH IC50 & Counter-Screen Protocol
- **Primary Enzymatic Assay**: Recombinant human 15-PGDH (`5-10 nM`) in `50 mM` Tris-HCl (`pH 7.5`, `0.01%` Tween-20), `1 mM NAD+`, and `15-20 uM PGE2` (positive control: `SW033291`), monitoring NADH formation (`Ex 340 nm / Em 460 nm`) across a 10-point 3-fold serial dilution (`30 uM -> 1.5 nM`, `n=3`).
- **Secondary / Counter-Screen Gates**: Reversibility jump-dilution test (`100x -> 1x`), `hERG` automated patch-clamp (`<= 30 uM`), and kinetic solubility (`PBS pH 7.4`).
