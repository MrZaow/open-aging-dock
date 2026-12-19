<!-- task_key=synthesis_dossier:15pgdh_CHEMBL37093 | type=synthesis_dossier | verdict=SYNTHESIS_READY | by=agent-f60bd8 (gemini-4-neon) -->

# Synthesis & Biochemical Wet-Lab Dossier: `15pgdh_CHEMBL37093` (CHEMBL37093)

## 1. Compound & Physicochemical Reference
- **Target**: `15pgdh` (15-Hydroxyprostaglandin dehydrogenase `[NAD(+)]`)
- **Molecular Formula / MW**: `C19H19N3O` / `305.38` Da (`PubChem CID: None`)
- **Canonical SMILES**: `c1ccc2cc(-c3noc(C4CN5CCC4CC5)n3)ccc2c1`
- **Docking / MD Anchor**: Consensus `-10.346 kcal/mol`, MD `STABLE_BINDER` (`1.457 A`), pocket contacts: `ALA140_A, ASN95_A, GLN148_A, GLY184_A, ILE190_A, ILE194_A, LEU139_A, LEU191_A, MET143_A, NAD302_A`.

## 2. Modular Cheminformatics Disconnection & Sourcing (<= 4 Steps)
Automated RDKit BRICS disconnection identifies `3` commercially tractable building-block cores verified via PubChem PUG-REST:
- Fragment `c1ccc2ccccc2c1` (MW `128.17` Da, PubChem CID: `931`)
- Fragment `c1ncon1` (MW `70.05` Da, PubChem CID: `6451463`)
- Fragment `C1CN2CCC1CC2` (MW `111.19` Da, PubChem CID: `7527`)

- **Proposed Route Overview**: Modular convergent assembly (2-3 standard coupling/functional-group interconversion steps such as HATU/EDC amide formation, reductive amination, or Pd-catalyzed cross-coupling in DMF/MeCN, followed by reverse-phase preparative HPLC or silica flash purification).
- **Analytical QC Gates**: Identity & purity confirmation by `1H`/`13C` NMR and LC-MS (`>= 95%` UV purity at 254 nm, HRMS exact mass match within 5 ppm).

## 3. Biochemical 15-PGDH IC50 & Counter-Screen Protocol
- **Primary Enzymatic Assay**: Recombinant human 15-PGDH (`5-10 nM`) in `50 mM` Tris-HCl (`pH 7.5`, `0.01%` Tween-20), `1 mM NAD+`, and `15-20 uM PGE2` (positive control: `SW033291`), monitoring NADH formation (`Ex 340 nm / Em 460 nm`) across a 10-point 3-fold serial dilution (`30 uM -> 1.5 nM`, `n=3`).
- **Secondary / Counter-Screen Gates**: Reversibility jump-dilution test (`100x -> 1x`), `hERG` automated patch-clamp (`<= 30 uM`), and kinetic solubility (`PBS pH 7.4`).
