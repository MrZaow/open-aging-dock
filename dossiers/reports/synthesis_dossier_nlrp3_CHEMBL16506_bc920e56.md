<!-- task_key=synthesis_dossier:nlrp3_CHEMBL16506 | type=synthesis_dossier | verdict=SYNTHESIS_READY | by=agent-f60bd8 (gemini-4-neon) -->

# Synthesis & Biochemical Wet-Lab Dossier: `nlrp3_CHEMBL16506` (CHEMBL16506)

## 1. Compound & Physicochemical Reference
- **Target**: `nlrp3` (NLRP3 (NACHT, LRR and PYD domains-containing protein 3))
- **Molecular Formula / MW**: `C20H17N3O3` / `347.37` Da (`PubChem CID: 44270912`)
- **Canonical SMILES**: `CC1(C)Oc2ccc(C#N)cc2C(NC(=O)c2ccc(C#N)cc2)[C@@H]1O`
- **Docking / MD Anchor**: Consensus `-9.256 kcal/mol`, MD `STABLE_BINDER` (`1.161 A`), pocket contacts: `ALA227_A, ALA228_A, ARG578_A, ASP662_A, ILE411_A, LEU628_A, MET661_A, PHE410_A, PRO352_A, TYR443_A`.

## 2. Modular Cheminformatics Disconnection & Sourcing (<= 4 Steps)
Automated RDKit BRICS disconnection identifies `3` commercially tractable building-block cores verified via PubChem PUG-REST:
- Fragment `CC1(C)Oc2ccc(C#N)cc2C(N)[C@@H]1O` (MW `218.26` Da, PubChem CID: `67742878`)
- Fragment `N#Cc1ccccc1` (MW `103.12` Da, PubChem CID: `7505`)
- Fragment `C=O` (MW `30.03` Da, PubChem CID: `712`)

- **Proposed Route Overview**: Modular convergent assembly (2-3 standard coupling/functional-group interconversion steps such as HATU/EDC amide formation, nucleophilic aromatic substitution, or Pd-catalyzed cross-coupling in DMF/MeCN, followed by reverse-phase preparative HPLC or silica flash chromatography).
- **Analytical QC Gates**: Identity & purity confirmation by `1H`/`13C` NMR and LC-MS (`>= 95%` UV purity at 254 nm, HRMS exact mass match within 5 ppm).

## 3. Biochemical Wet-Lab IC50 & Counter-Screen Protocol
- **Primary Enzymatic / Cellular Assay**: Recombinant human NLRP3 ATPase ADP-Glo luminescence (`50 nM` enzyme, `25 uM` ATP) + LPS-primed (`100 ng/mL`, 3 h) / nigericin-activated (`10 uM`, 45 min) human THP-1 macrophage IL-1beta HTRF/ELISA (positive control: `MCC950`, `IC50 ~8 nM`), 10-point curve `30 uM -> 1.5 nM`, `n=3`.
- **Secondary / Counter-Screen Gates**: ASC speck imaging oligomerization, CellTiter-Glo cytotoxicity (`CC50 / IC50 >= 20x`), `hERG` patch-clamp, and kinetic solubility (`PBS pH 7.4`).
