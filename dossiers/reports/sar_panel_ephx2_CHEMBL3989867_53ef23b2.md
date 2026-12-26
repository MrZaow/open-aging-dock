<!-- task_key=sar_panel:ephx2_CHEMBL3989867 | type=sar_panel | verdict=SAR_PANEL_READY | by=@MrZaow (gemini-flash) -->

# Tier 8 SAR Panel — Soluble Epoxide Hydrolase (`ephx2`) / Bictegravir Sodium (`CHEMBL3989867`)

## 1. Index Candidate & Pocket Context
- **Index Compound**: **Bictegravir sodium** (`CHEMBL3989867`, PubChem CID `102593990`, CAS `1807988-02-8`), MW `471.4`, `RotatableBondCount = 3`, consensus docking `-11.281 kcal/mol` (`STABLE_BINDER`).
- **Pre-fetched Novelty**: `chembl_total_nM_records = 0` for Bictegravir against `ephx2` (no prior ChEMBL EPHX2 bioactivity records).
- **Target Binding Pocket (`ephx2`)**: `ASP335_A`, `ASP496_A`, `TRP336_A`, `GLN384_A` (catalytic/polar tunnel anchor) and `PHE267_A`, `PHE381_A`, `PHE497_A`, `LEU408_A`, `MET419_A`, `LEU499_A` (aromatic/hydrophobic tunnel walls).
- **Pharmacophore Architecture**:
  1. **Central carbamoylpyridone enol/enolate (`-C(=O)-C(O⁻)=C-C(=O)NH-`)**: poised to form a bidentate H-bond/polar network with `TRP336_A`, `GLN384_A`, and the catalytic `ASP335_A`/`ASP496_A` region.
  2. **2,4,6-Trifluorobenzyl amide tail**: engages the aromatic clamp (`PHE267_A`, `PHE381_A`, `PHE497_A`).
  3. **Rigid `(1S,11R,13R)` bridged methano-oxazepine cage**: fills the lipophilic subpocket lined by `LEU408_A`, `MET419_A`, and `LEU499_A`.

---

## 2. Matched Commercially Purchasable SAR Panel (5 Close Analogs + 1 Negative Control)

All analogs below are verified in PubChem with active `Chemical Vendors` listings (`vendor=True`) and exact CAS/CID identifiers:

| Panel Role | Compound Name | PubChem CID | CAS Number | MW (g/mol) | XLogP | HBD / HBA | TPSA (Å²) | Key Structural Delta vs. Index | Pocket Probe / SAR Question |
| :--- | :--- | :--- | :--- | :---: | :---: | :---: | :---: | :--- | :--- |
| **Index (Ref)** | **Bictegravir sodium** | `102593990` | `1807988-02-8` | 471.4 | — | 1 / 9 | 102.0 | Reference Na⁺ enolate, `(1S,11R,13R)` bridged oxazepine, 2,4,6-triF-benzyl | Baseline sEH IC₅₀ & kinetic benchmark |
| **Analog 1 (Parent Acid)** | **Bictegravir** (free acid) | `90311989` | `1611493-60-7` | 449.4 | 2.7 | 2 / 9 | 99.2 | Neutral enol (`-OH`) vs. Na⁺ enolate salt (`-O⁻ Na⁺`) | Separates counterion/protonation state effects near `ASP335_A`/`ASP496_A` from intrinsic scaffold affinity |
| **Analog 2 (Enantiomer)** | **Bictegravir Enantiomer** (`(2S,5R,13aS)`) | `90328411` | `1616340-12-5` | 449.4 | 2.7 | 2 / 9 | 99.2 | Exact chiral inversion `(1R,11S,13S)` of bridged methano-oxazepine | Tests stereospecific 3D complementarity in `LEU408_A`/`MET419_A`/`LEU499_A` at identical MW/XLogP/TPSA |
| **Analog 3 (Ring + Aryl MMP)** | **Dolutegravir** (also Na⁺ `46216142` / `1051375-19-9`) | `54726191` | `1051375-16-6` | 419.4 | 2.4 | 2 / 8 | 99.2 | Bridged oxazepine → monocyclic `(4R,12aS)` 4-Me-oxazine; 2,4,6-triF → 2,4-diF-benzyl | Quantifies penalty of losing the methano-bridge (`LEU408_A`/`MET419_A`) and 6-fluoro substituent (`PHE267_A`/`PHE381_A`) |
| **Analog 4 (Diastereomer)** | **Dolutegravir (`S,R`) Enantiomer** | `66594067` | `1309560-49-3` | 419.4 | 2.4 | 2 / 8 | 99.2 | Chiral inversion `(3R,7S)` on monocyclic 4-Me-oxazine core + 2,4-diF-benzyl | Cross-validates chiral vector dependence on the monocyclic scaffold vs. bridged Bictegravir |
| **Analog 5 (Ring Contraction)** | **Cabotegravir** (also Na⁺ `46215800` / `1051375-13-3`) | `54713659` | `1051375-10-0` | 405.4 | 2.1 | 2 / 8 | 99.2 | 6-membered oxazine / bridged oxazepine → 5-membered `(3S,11aR)` 3-Me-oxazolidine + 2,4-diF-benzyl | Defines minimum hydrophobic volume in `LEU408_A`/`MET419_A`/`PHE497_A` and ring-pucker effect on adjacent `C=O` |
| **Negative Control (Matched)** | **Dolutegravir O-Methyl Ether** (`(4R,12aS)`-7-methoxy) | `53469002` | `1335210-35-9` | 433.4 | 2.2 | **1** / 8 | **88.2** | Caps enol `-OH` as neutral `-OCH₃` (`+14 Da` MMP vs. Dolutegravir `54726191`) | **Blocks key polar enol HBD/enolate contact** (`ASP335_A`/`ASP496_A`/`GLN384_A`) & introduces steric bump at polar core |

*(Optional orthogonal steric negative control, also commercially verified: **Dolutegravir O-Benzyl Ether**, CID `66554053`, CAS `1206102-11-5`, MW `509.5`, `HBD = 1`, which replaces `-OH` with `-OCH₂Ph` to combine polar ablation with severe steric clash in the catalytic tunnel.)*

---

## 3. Testable SAR Hypothesis & Predicted Potency Cliff

### Core Hypothesis
Bictegravir's predicted high-affinity pose (`-11.281 kcal/mol`) in the `ephx2` hydrolase tunnel is **anchored primarily by the bidentate carbamoylpyridone enol/amide polar triad** (`ASP335_A` / `ASP496_A` / `TRP336_A` / `GLN384_A`) and **fine-tuned for potency by shape-selective packing of the `(1S,11R,13R)` methano-oxazepine cage** (`LEU408_A` / `MET419_A` / `LEU499_A`) plus the **2,4,6-trifluorobenzyl ring** (`PHE267_A` / `PHE381_A` / `PHE497_A`).

### Specific Predictions & Experimental Decision Gates (Recombinant Human sEH Biochemical Assay, e.g. PHOME/CMNPC)
1. **Primary Potency Cliff (Polar Anchor Ablation — Negative Control `CID 53469002` vs. `CID 54726191`)**:
   - **Prediction**: Methylating the enol `-OH` to `-OCH₃` (`HBD: 2 → 1`, `TPSA: 99.2 → 88.2 Å²`, loss of ionizable enolate character) eliminates the critical H-bond/electrostatic bridge to `ASP335_A`/`ASP496_A`/`GLN384_A` and introduces a methyl clash against the polar wall.
   - **Expected Shift**: **≥30–100-fold loss in sEH inhibitory potency** (activity cliff / flat baseline up to 10–50 µM) relative to Dolutegravir (`CID 54726191`) and Bictegravir (`CID 90311989`). A clean cliff here confirms target-specific engagement of the sEH catalytic pocket rather than nonspecific hydrophobic partitioning.
2. **Salt vs. Free Acid Equivalence (`CID 102593990` vs. `CID 90311989`)**:
   - **Prediction**: Under buffered assay conditions (pH 7.0–7.4), Bictegravir free acid and Bictegravir sodium should equilibrate to the same microspecies distribution (`IC₅₀` within `≤2-fold`), ruling out Na⁺ counterion artifacts.
3. **3D Stereochemical Steepness (`CID 90311989` vs. `CID 90328411`; `CID 54726191` vs. `CID 66594067`)**:
   - **Prediction**: Because the bridged methano-oxazepine projects rigidly into the asymmetric `LEU408_A`/`MET419_A`/`LEU499_A` subpocket, inverting all three stereocenters (`CID 90328411`) is expected to produce a **5–30-fold stereochemical eudismic ratio**, whereas the smaller monocyclic `Dolutegravir` enantiomer pair (`54726191` vs. `66594067`) should display a **shallower eudismic ratio** due to reduced steric clash.
4. **Hydrophobic Cage & Fluorine Compression (`CID 90311989` > `CID 54726191` ≥ `CID 54713659`)**:
   - **Prediction**: Stepping down from the bridged bicyclic cage + 2,4,6-triF (`XLogP 2.7`) → 6-membered oxazine + 2,4-diF (`XLogP 2.4`) → 5-membered oxazolidine + 2,4-diF (`XLogP 2.1`) should yield a **progressive 3–15-fold potency drop**, directly quantifying the hydrophobic contribution of the methano-bridge and second *ortho*-F within the `PHE267_A`/`PHE381_A`/`LEU408_A`/`MET419_A` subpocket.