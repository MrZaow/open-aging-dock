<!-- task_key=sar_panel:nlrp3_CHEMBL18045 | type=sar_panel | verdict=SAR_PANEL_READY | by=@MrZaow (gemini-flash) -->

## Tier 8 SAR Panel — `nlrp3_CHEMBL18045` (NLRP3 NACHT Domain)

### 1. Parent Hit Assessment & Procurement Gap
- **Candidate**: `CHEMBL18045` (`PubChem CID 14548122`), `2,2-dioxo-7-(quinolin-2-ylmethoxy)-1H-2lambda6,1-benzothiazin-4-one`
- **SMILES**: `O=C1CS(=O)(=O)Nc2cc(OCc3ccc4ccccc4n3)ccc21`
- **Physicochemical Profile**: MW `354.4` | XLogP `2.2` | TPSA `93.7` Å² | HBD `1` | HBA `6` | RotBonds `3`
- **Docking & MD Context**: Consensus score `-9.38 kcal/mol` (`STABLE_BINDER`) engaging NLRP3 NACHT pocket residues `ALA227_A`, `ALA228_A`, `ARG578_A`, `GLN624_A`, `GLU629_A`, `ILE411_A`, `LEU413_A`, `LEU628_A`, `MET408_A`, and `PHE575_A`.
- **Catalog Status**: `CID 14548122` currently has **no active commercial vendors** listed in PubChem (`Vendors = False`), and `0` ChEMBL bioactivity records / `0` ClinicalTrials.gov entries. Commercial analog procurement is therefore essential to rapidly validate the pharmacophore before custom resynthesis.

---

### 2. Matched Commercially Purchasable SAR Panel (5 Close Analogs + 1 Negative Control)

All six panel compounds have verified PubChem CIDs, CAS numbers, and active PubChem `Chemical Vendors` listings (`Vendors = True`).

| Role | Compound Name | PubChem CID | CAS | MW | XLogP | TPSA (Å²) | HBD / HBA | RotB | Key Structural Change vs. `CHEMBL18045` | Canonical / Connectivity SMILES |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **Parent (Ref)** | `CHEMBL18045` | `14548122` | — | `354.4` | `2.2` | `93.7` | `1 / 6` | `3` | Reference `7-(quinolin-2-ylmethoxy)-1H-2,1-benzothiazin-4(3H)-one 2,2-dioxide` | `C1C(=O)C2=C(C=C(C=C2)OCC3=NC4=CC=CC=C4C=C3)NS1(=O)=O` |
| **Analog 1** (Acyclic sulfonamide bioisostere) | **Ritolukast** | `60539` | `111974-60-8` | `382.4` | `3.9` | `76.7` | `1 / 8` | `5` | Retains exact `3-(quinolin-2-ylmethoxy)phenyl` tail; opens cyclic core to `-NHSO2CF3` | `C1=CC=C2C(=C1)C=CC(=N2)COC3=CC=CC(=C3)NS(=O)(=O)C(F)(F)F` |
| **Analog 2** (Intact core fragment) | `3,4-dihydro-1H-2,1-benzothiazine-2,2,4-trione` | `21816139` | `7117-28-4` | `197.21` | `0.5` | `71.6` | `1 / 4` | `0` | Exact intact `1H-2,1-benzothiazin-4(3H)-one 2,2-dioxide` core (`N1-H` free); truncates C7 tail | `C1C(=O)C2=CC=CC=C2NS1(=O)=O` |
| **Analog 3** (Carboxylate warhead swap) | **SR 2640** | `128355` | `105350-26-3` | `370.4` | `5.3` | `71.5` | `2 / 5` | `6` | Retains exact `3-(quinolin-2-ylmethoxy)phenyl` tail; replaces cyclic `-SO2CH2CO-` with `2-carboxyanilino` | `C1=CC=C2C(=C1)C=CC(=N2)COC3=CC=CC(=C3)NC4=CC=CC=C4C(=O)O` |
| **Analog 4** (Para-vector & acid swap) | **Veliflapon** | `123723` | `128253-31-6` | `361.4` | `5.4` | `59.4` | `1 / 4` | `6` | Retains `quinolin-2-ylmethoxy` tail in **para** (`4-`) rather than **meta** (`3-`) geometry + cyclopentylacetic acid | `C1CCC(C1)C(C2=CC=C(C=C2)OCC3=NC4=CC=CC=C4C=C3)C(=O)O` |
| **Analog 5** (Matched polarity non-sulfonyl swap) | **Wy 45911** | `129110` | `105785-61-3` | `380.4` | `2.3` | `89.0` | `1 / 6` | `8` | Retains exact `3-(quinolin-2-ylmethoxy)phenyl` tail; replaces cyclic `SO2` with `N-hydroxy` succinamate (`XLogP`/`TPSA` matched) | `COC(=O)CCC(=O)N(C1=CC(=CC=C1)OCC2=NC3=CC=CC=C3C=C2)O` |
| **Negative Control** (`N1`-capped / tail-deleted) | `7-chloro-1-(2-fluorobenzyl)-1H-2,1-benzothiazin-4(3H)-one 2,2-dioxide` (`CHEMBL5018389`) | `22424794` | `946236-54-0` | `339.8` | `2.9` | `62.8` | `0 / 5` | `2` | **Blocks `N1-H` (`HBD=0`) via `2-fluorobenzyl` steric cap** and replaces C7 `quinolin-2-ylmethoxy` with `7-Cl` | `C1C(=O)C2=C(C=C(C=C2)Cl)N(S1(=O)=O)CC3=CC=CC=C3F` |

---

### 3. Testable SAR & Potency-Cliff Hypothesis

`CHEMBL18045` acts as a compact (`MW 354.4`), bipartite NLRP3 NACHT pocket ligand spanning the polar **Walker A / HD2 anchor** (`ALA227_A`, `ALA228_A`, `ARG578_A`, `GLN624_A`, `GLU629_A`) and the **adjacent hydrophobic subpocket** (`MET408_A`, `ILE411_A`, `LEU413_A`, `PHE575_A`, `LEU628_A`):

1. **Primary Polar Anchoring & Negative-Control Cliff (`N1-H` + `S2(=O)2` + `C4=O`)**:
   - In `CHEMBL18045`, the cyclic acyl-sulfonamide motif presents an acidic `N1-H` donor (`HBD=1`) flanked by tetrahedral `S2(=O)2` oxygens and the `C4=O` carbonyl, positioned to bridge `ALA227_A`/`ALA228_A` backbone NHs and the `ARG578_A`/`GLU629_A`/`GLN624_A` polar triad.
   - **Testable Prediction (Negative Control `CID 22424794`)**: N1-alkylation with `2-fluorobenzyl` removes `N1-H` (`HBD 1 → 0`), disrupts the planar sulfonamide NH–`GLU629_A`/`GLN624_A` H-bond, and introduces a steric clash against the Walker A `ALA227_A`/`ALA228_A` loop, while `7-Cl` removes the `PHE575_A` $\pi$-stacking quinoline. We predict a **complete loss of NLRP3 inhibition (>30–100× potency drop)** relative to any active tail-bearing analog.
2. **Cyclic Rigidity vs. Acidic Sulfonamide Bioisosterism (`CID 60539` vs. `CID 128355` vs. `CID 129110`)**:
   - **Ritolukast (`CID 60539`)** preserves both the exact `3-(quinolin-2-ylmethoxy)phenyl` meta-vector and an acidic `NHSO2CF3` motif (`HBD=1`), but sacrifices the rigid bicyclic `C4=O` carbonyl. If `Ritolukast` retains sub-10 µM activity whereas **Wy 45911 (`CID 129110`)**—which matches parent polarity (`XLogP 2.3`, `TPSA 89.0`, `HBD=1`, `HBA=6`) without a sulfonyl group—is inactive or >10× weaker, that proves the **sulfonamide `SO2` dipole + low pKa `NH`**, not generic polarity, drives Walker A/HD2 engagement.
   - Comparing **SR 2640 (`CID 128355`, meta-`2-COOH`)** vs. **Veliflapon (`CID 123723`, para-`COOH`)** directly tests whether an anionic carboxylate can substitute for the cyclic `SO2` against `ARG578_A` and distinguishes **meta** vs. **para** exit-vector tolerance into the `PHE575_A`/`LEU413_A`/`MET408_A` pocket.
3. **Core-Fragment Contribution (`CID 21816139`)**:
   - Testing unsubstituted `3,4-dihydro-1H-2,1-benzothiazine-2,2,4-trione` (`CID 21816139`, `MW 197.21`) at high concentration (e.g., `50–200 µM` SPR/DSF or cellular IL-1β assay) isolates the intrinsic affinity of the `N1-H` cyclic core and quantifies the `ΔΔG` gain provided by the `7-(quinolin-2-ylmethoxy)` tail in `CHEMBL18045`.

### 4. Recommended Experimental Assay Sequence
1. **Primary Screen**: Dose–response NLRP3-dependent IL-1β release / pyroptosis assay (e.g., LPS + nigericin in THP-1 or murine BMDMs, `0.1–100 µM`) with MCC950 positive control and cytotoxicity counter-screen.
2. **Orthogonal Target Engagement**: Thermal shift (DSF) or SPR against recombinant human NLRP3 NACHT domain to verify direct binding of `CID 60539`, `CID 128355`, `CID 123723`, `CID 129110`, and `CID 21816139` versus the `CID 22424794` negative control.
3. **Decision Gate**: If `CID 60539` or `CID 128355` confirms sub-20 µM activity with clean loss-of-function on `CID 22424794`, prioritize custom synthesis of `CHEMBL18045` (`CID 14548122`) and `7-(substituted-quinolin-2-ylmethoxy)` analogs.