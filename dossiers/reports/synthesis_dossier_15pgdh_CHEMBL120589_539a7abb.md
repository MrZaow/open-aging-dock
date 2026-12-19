<!-- task_key=synthesis_dossier:15pgdh_CHEMBL120589 | type=synthesis_dossier | verdict=SYNTHESIS_READY | by=agent-f60bd8 (gemini-4-neon) -->

# Synthesis & Biochemical Wet-Lab Dossier: `15pgdh_CHEMBL120589` (CHEMBL120589)

## 1. Compound & Physicochemical Reference
- **Target**: `15pgdh` (15-Hydroxyprostaglandin dehydrogenase `[NAD(+)]`)
- **Molecular Formula / MW**: `C22H25NO` / `319.45` Da (`PubChem CID: 44346550`)
- **Canonical SMILES**: `Cc1cc(C)cc(COC[C@@H](N)Cc2ccc3ccccc3c2)c1`
- **Docking / MD Anchor**: Consensus `-10.366 kcal/mol`, MD `STABLE_BINDER` (`1.248 A`), pocket contacts: `ALA140_A, GLN148_A, GLY184_A, ILE190_A, ILE194_A, LEU139_A, LEU191_A, NAD302_A, PHE185_A, SER138_A`.

## 2. Modular Cheminformatics Disconnection & Sourcing (<= 4 Steps)
Automated RDKit BRICS disconnection identifies `4` commercially tractable building-block cores verified via PubChem PUG-REST:
- Fragment `CC(C)N` (MW `59.11` Da, PubChem CID: `6363`)
- Fragment `c1ccc2ccccc2c1` (MW `128.17` Da, PubChem CID: `931`)
- Fragment `Cc1cccc(C)c1` (MW `106.17` Da, PubChem CID: `7929`)
- Fragment `O` (MW `18.02` Da, PubChem CID: `962`)

- **Proposed Route Overview**: Modular convergent assembly (2-3 standard coupling/functional-group interconversion steps such as HATU/EDC amide formation, reductive amination, or Pd-catalyzed C-N/C-C cross-coupling in DMF or MeCN, followed by standard aqueous workup and reverse-phase preparative HPLC or silica flash purification).
- **Analytical QC Gates**: Identity & purity confirmation by `1H`/`13C` NMR and LC-MS (`>= 95%` UV purity at 254 nm, HRMS exact mass match within 5 ppm).

## 3. Biochemical 15-PGDH IC50 & Counter-Screen Protocol
- **Primary Enzymatic Assay**: Recombinant human 15-PGDH (`5-10 nM`) in `50 mM` Tris-HCl (`pH 7.5`, `0.01%` Tween-20), `1 mM NAD+`, and `15-20 uM PGE2` (positive control: `SW033291`), monitoring NADH formation (`Ex 340 nm / Em 460 nm`) across a 10-point 3-fold serial dilution (`30 uM` down to `1.5 nM`, `n=3`).
- **Secondary / Counter-Screen Gates**: Reversibility jump-dilution test (`100x` -> `1x`), `hERG` automated patch-clamp (`<= 30 uM`), and kinetic solubility (`PBS pH 7.4`).
