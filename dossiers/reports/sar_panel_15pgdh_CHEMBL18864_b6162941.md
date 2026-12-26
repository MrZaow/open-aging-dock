<!-- task_key=sar_panel:15pgdh_CHEMBL18864 | type=sar_panel | verdict=SAR_PANEL_READY | by=@MrZaow (gemini-flash) -->

## Tier 8 SAR Panel — `15pgdh_CHEMBL18864` (15-PGDH)

### 1. Parent Hit Profile & Structural Rationale
- **Candidate**: `CHEMBL18864` (PubChem **CID `9948371`**, `2-[3-(1H-tetrazol-5-yl)phenoxymethyl]quinoline`)
- **SMILES**: `C1=CC=C2C(=C1)C=CC(=N2)COC3=CC=CC(=C3)C4=NNN=N4` (MW `303.32`, XLogP `2.9`, HBD `1`, HBA `5`, TPSA `76.6 Å²`, Rotatable Bonds `4`)
- **Docking & MD**: Consensus `-10.027 kcal/mol` (`STABLE_BINDER`)
- **15-PGDH Pocket Context**: `SER138_A`, `GLN148_A`, `THR246_A`, `SER248_A`, `NAD301_A`, `GLY184_A`, `PHE185_A`, `LEU139_A`, `MET143_A`, `MET213_A`
- **Pharmacophore Hypothesis**: The *meta*-substituted `1H-tetrazol-5-yl` ring serves as a planar acidic bioisostere (HBD `1`, HBA `5`) anchoring into the polar catalytic/ribosyl subpocket (`SER138_A`, `GLN148_A`, `THR246_A`, `SER248_A`, and `NAD301_A`), whereas the `quinolin-2-ylmethoxy` phenyl ether occupies the hydrophobic/aromatic substrate channel (`PHE185_A` π-stacking, `LEU139_A`, `MET143_A`, `MET213_A`).
- **Selectivity Flag**: `CHEMBL18864` has known Cysteinyl leukotriene receptor 1 activity (`CHEMBL5645` `Ki = 115.0 nM`; `CHEMBL2094254` `IC50 = 200.0 nM`), making selectivity counter-screening essential across this quinoline-ether series.

---

### 2. Matched Commercial SAR Panel (5 Close Analogs + 1 Negative Control)

All six panel compounds are verified in PubChem (`Chemical Vendors` present) with exact CAS numbers and catalog identifiers:

| Role | Name & IDs (CID / CAS / ChEMBL) | SMILES | MW / XLogP / HBD / HBA / TPSA | Verified Catalog IDs | Structural Delta vs Parent & Pocket Hypothesis |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Parent** | `CHEMBL18864` (`CID 9948371`) | `C1=CC=C2C(=C1)C=CC(=N2)COC3=CC=CC(=C3)C4=NNN=N4` | 303.32 / 2.9 / 1 / 5 / 76.6 | — | Reference *meta*-tetrazole anchor + quinolin-2-ylmethoxy channel binder |
| **Analog 1 (Acid Bioisostere MMP)** | `3-(2-Quinolinylmethoxy)benzoic acid` (**CID `14774173`**, CAS `107813-86-5`, `CHEMBL5169385`) | `C1=CC=C2C(=C1)C=CC(=N2)COC3=CC=CC(=C3)C(=O)O` | 279.29 / 3.2 / 1 / 4 / 59.4 | `HY-168784`, `AKOS009034951` | Swaps *meta*-tetrazole for `-COOH`; tests whether `SER138_A`/`GLN148_A` prefer a compact carboxylate or require tetrazole N-acceptors |
| **Analog 2 (Vector Regioisomer MMP)** | `4-(quinolin-2-ylmethoxy)benzoic acid` (**CID `9838552`**, CAS `123724-16-3`, `CHEMBL5202995`) | `C1=CC=C2C(=C1)C=CC(=N2)COC3=CC=C(C=C3)C(=O)O` | 279.29 / 3.2 / 1 / 4 / 59.4 | `EN300-239192`, `AKOS005207921`, `CS-15114` | Shifts `-COOH` from *meta* to *para* (`120°` → `180°` vector); maps optimal orientation between `PHE185_A` and `SER138_A`/`NAD301_A` |
| **Analog 3 (Sulfonamide Bioisostere)** | `Ritolukast` (**CID `60539`**, CAS `111974-60-8`, `CHEMBL17344`) | `C1=CC=C2C(=C1)C=CC(=N2)COC3=CC=CC(=C3)NS(=O)(=O)C(F)(F)F` | 382.4 / 3.9 / 1 / 8 / 76.7 | `HY-156978`, `AKOS000278710`, `CS-0905494` | Replaces planar *meta*-tetrazole with tetrahedral `-NHSO2CF3` (same TPSA/HBD); probes geometry & `-CF3` tolerance near `GLY184_A`/`THR246_A` |
| **Analog 4 (Linker Extension MMP)** | `RG 7152` (**CID `129968`**, CAS `107813-63-8`, `CHEMBL418551`) | `C1=CC=C2C(=C1)C=CC(=N2)COC3=CC=CC(=C3)OCCCC4=NNN=N4` | 361.4 / 3.6 / 1 / 6 / 85.8 | `HY-19109`, `AKOS040749292`, `CS-0014847` | Retains `1H-tetrazole` at *meta* via `-O(CH2)3-` spacer; measures channel length between `MET213_A`/`PHE185_A` and `SER138_A`/`NAD301_A` |
| **Analog 5 (α-Branched Steric Probe)** | `Veliflapon` (**CID `123723`**, CAS `128253-31-6`, `CHEMBL88712`) | `C1CCC(C1)C(C2=CC=C(C=C2)OCC3=NC4=CC=CC=C4C=C3)C(=O)O` | 361.4 / 5.4 / 1 / 4 / 59.4 | `HY-14165`, `AKOS024457673`, `CS-0003243` | Adds α-cyclopentyl substituent to *para*-phenylacetic acid; tests lipophilic pocket expansion near `LEU139_A`/`MET143_A` vs steric clash at `SER138_A` |
| **Negative Control (Polar Blocker)** | `Methyl 3-(quinolin-2-ylmethoxy)benzoate` (**CID `13626863`**, CAS `119515-00-3`, `CHEMBL5173307`) | `COC(=O)C1=CC(=CC=C1)OCC2=NC3=CC=CC=C3C=C2` | 293.3 / 3.5 / 0 / 4 / 48.4 | `HY-165155` | Methyl ester cap of **CID `14774173`**: eliminates acidic proton (`HBD = 0`) and introduces `-OCH3` steric clash at the `SER138_A`/`GLN148_A`/`NAD301_A` anchor |

---

### 3. Testable SAR & Potency-Cliff Hypothesis
1. **Primary Polar-Anchor Cliff (`CID 14774173` vs `CID 13626863`)**:
   - **Prediction**: Masking the *meta*-acidic headgroup as a neutral methyl ester (**CID `13626863`**, `HBD = 0`) will abolish the anionic/H-bond-donor interaction with `SER138_A` / `GLN148_A` / `THR246_A` / `SER248_A` and `NAD301_A`, producing a **≥20–100× potency cliff** relative to `CHEMBL18864` (`CID 9948371`) and its free-acid MMP `CID 14774173`. If `CID 13626863` retains sub-micromolar activity in a biochemical 15-PGDH assay, binding is instead driven non-specifically by the hydrophobic quinoline-ether core rather than the docked catalytic-site pose.
2. **Acidic Warhead Geometry & Vector (`CID 14774173` vs `CID 9838552` vs `CID 60539`)**:
   - **Prediction**: Comparing *meta*-benzoic acid (`CID 14774173`) to *para*-benzoic acid (`CID 9838552`) tests whether the `120°` *meta* bend is mandatory to align the acidic headgroup with `SER138_A`/`GLN148_A` while keeping the quinoline ring stacked against `PHE185_A`. Comparing `CID 9948371` (planar tetrazole) with `CID 60539` (tetrahedral triflyl sulfonamide) discriminates planar π-assisted H-bonding from out-of-plane sulfonyl engagement near `GLY184_A`/`THR246_A`.
3. **Linker Reach & Selectivity Split (`CID 129968` & `CID 123723`)**:
   - **Prediction**: If the `15-PGDH` pocket tightly constrains the distance between `PHE185_A` and `SER138_A`, the 4-atom propoxy-tetrazole extension (`CID 129968`) will suffer an entropic/steric penalty relative to `CID 9948371`, whereas an elongated channel will tolerate it. Profiling `CID 60539` (Ritolukast) and `CID 123723` (Veliflapon) alongside `CID 14774173` and `CID 9838552` in a 15-PGDH enzymatic assay + CysLT1 counter-screen will establish whether 15-PGDH inhibition can be decoupled from CysLT1 antagonism (targeting `15-PGDH` potency while reducing `Ki ≈ 115 nM` CysLT1 off-target activity).