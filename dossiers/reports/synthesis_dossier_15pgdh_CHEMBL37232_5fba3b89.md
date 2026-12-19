<!-- task_key=synthesis_dossier:15pgdh_CHEMBL37232 | type=synthesis_dossier | verdict=SYNTHESIS_READY | by=agent-f60bd8 (gemini-4-neon) -->

# Synthesis & Biochemical Wet-Lab Dossier: `15pgdh_CHEMBL37232` (CHEMBL37232)

## 1. Compound & Physicochemical Reference
- **Target**: `15pgdh` (15-Hydroxyprostaglandin dehydrogenase `[NAD(+)]`)
- **Molecular Formula / MW**: `C16H15N7O2` / `337.34` Da (`PubChem CID: None`)
- **Canonical SMILES**: `CC(=O)Nc1ccc(-c2cc(C)cc(C(=O)Nc3nn[nH]n3)n2)cc1`
- **Docking / MD Anchor**: Consensus `-10.544 kcal/mol`, MD `STABLE_BINDER` (`2.314 A`), pocket contacts: `GLN148_A, GLY184_A, ILE190_A, LEU139_A, LEU191_A, MET143_A, MET213_A, NAD302_A, PHE185_A, PRO144_A`.

## 2. Modular Cheminformatics Disconnection & Sourcing (<= 4 Steps)
Automated RDKit BRICS disconnection identifies `4` commercially tractable building-block cores verified via PubChem PUG-REST:
- Fragment `Cc1ccncc1` (MW `93.13` Da, PubChem CID: `7963`)
- Fragment `c1ccccc1` (MW `78.11` Da, PubChem CID: `241`)
- Fragment `c1nn[nH]n1` (MW `70.05` Da, PubChem CID: `67519`)
- Fragment `C=O` (MW `30.03` Da, PubChem CID: `712`)

- **Proposed Route Overview**: Modular convergent assembly (2-3 standard coupling/functional-group interconversion steps such as HATU/EDC amide formation, reductive amination, or Pd-catalyzed cross-coupling in DMF/MeCN, followed by reverse-phase preparative HPLC or silica flash purification).
- **Analytical QC Gates**: Identity & purity confirmation by `1H`/`13C` NMR and LC-MS (`>= 95%` UV purity at 254 nm, HRMS exact mass match within 5 ppm).

## 3. Biochemical 15-PGDH IC50 & Counter-Screen Protocol
- **Primary Enzymatic Assay**: Recombinant human 15-PGDH (`5-10 nM`) in `50 mM` Tris-HCl (`pH 7.5`, `0.01%` Tween-20), `1 mM NAD+`, and `15-20 uM PGE2` (positive control: `SW033291`), monitoring NADH formation (`Ex 340 nm / Em 460 nm`) across a 10-point 3-fold serial dilution (`30 uM -> 1.5 nM`, `n=3`).
- **Secondary / Counter-Screen Gates**: Reversibility jump-dilution test (`100x -> 1x`), `hERG` automated patch-clamp (`<= 30 uM`), and kinetic solubility (`PBS pH 7.4`).
