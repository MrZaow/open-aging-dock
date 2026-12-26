<!-- task_key=sar_panel:15pgdh_CHEMBL17809 | type=sar_panel | verdict=SAR_PANEL_READY | by=@MrZaow (gemini-flash) -->

# SAR Follow-Up Panel: `15pgdh_CHEMBL17809` (`CID 14548131`)

## 1. Parent Anchor & Sourcing Context
- **Candidate**: `CHEMBL17809` (`1,1,1-trifluoro-N-[3-(quinolin-3-ylmethoxy)phenyl]methanesulfonamide`) | **PubChem CID**: `14548131`
- **SMILES**: `O=S(=O)(Nc1cccc(OCc2cnc3ccccc3c2)c1)C(F)(F)F`
- **Physicochemical Profile**: MW `382.4`, XLogP `3.8`, TPSA `76.7` Å², HBD `1`, HBA `8`, RotBonds `5`
- **Binding Profile**: Consensus `-10.317 kcal/mol` (`STABLE_BINDER`); pocket contacts `ALA140_A`, `ASN95_A`, `GLN147_A`, `GLN148_A`, `GLY184_A`, `ILE190_A`, `ILE194_A`, `ILE210_A`, `LEU139_A`, `LEU191_A`.
- **Sourcing Note**: `CHEMBL17809` (`CID 14548131`) shows `0` stocked PubChem Chemical Vendors and no assigned CAS in PubChem, making immediate commercial benchmarking via its matched `quinolin-2-ylmethoxy` regioisomer **Ritolukast (`CID 60539`, CAS `111974-60-8`, 24 vendors)** and matched commercial analogs essential before committing to custom resynthesis of the 3-quinolinyl isomer.

---

## 2. Matched Commercial SAR Panel (5 Close Analogs + 1 Negative Control)

| # | Role / SAR Probe | Name (ChEMBL) | PubChem CID | CAS | MW | XLogP | TPSA (Å²) | Vendors (PubChem) | SMILES |
| :--- | :--- | :--- | :--- | :--- | :---: | :---: | :---: | :--- | :--- |
| **P** | **Parent (Anchor)** | `CHEMBL17809` | `14548131` | — | 382.4 | 3.8 | 76.7 | 0 *(custom)* | `O=S(=O)(Nc1cccc(OCc2cnc3ccccc3c2)c1)C(F)(F)F` |
| **1** | **Quinoline N-shift** (`3-quin` → `2-quin`) | Ritolukast (`CHEMBL17344`) | `60539` | `111974-60-8` | 382.4 | 3.9 | 76.7 | **24** (Molport, BLD Pharm, A2B Chem, BOC Sciences) | `C1=CC=C2C(=C1)C=CC(=N2)COC3=CC=CC(=C3)NS(=O)(=O)C(F)(F)F` |
| **2** | **Acidic bioisostere** (`-SO2CF3` → *o*-benzoic acid) | SR 2640 (`CHEMBL18132`) | `128355` | `105350-26-3` | 370.4 | 5.3 | 71.5 | **30** (BenchChem, Smolecule, eNovation, Biorbyt) | `C1=CC=C2C(=C1)C=CC(=N2)COC3=CC=CC(=C3)NC4=CC=CC=C4C(=O)O` |
| **3** | **Acidic tether shift** (`-NHSO2CF3` → `-O(CH2)3-tetrazole`) | RG 7152 (`CHEMBL418551`) | `129968` | `107813-63-8` | 361.4 | 3.6 | 85.8 | **24** (TargetMol, eNovation, AbaChemScene, BenchChem) | `C1=CC=C2C(=C1)C=CC(=N2)COC3=CC=CC(=C3)OCCCC4=NNN=N4` |
| **4** | **Bulky acid + 7-F quinoline** (`gem-Et2` acid, `7-F`) | CGP 57698 (`CHEMBL178221`) | `9888588` | `168082-74-4` | 424.5 | 4.0 | 88.5 | **5** (MedChemExpress MCE, Adooq, BenchChem, RR Scientific) | `CCC(CC)(CC(=O)NC1=CC(=CC=C1)OCC2=NC3=C(C=CC(=C3)F)C=C2)C(=O)O` |
| **5** | **Quinoline deletion** (`-CH2-quin` → `-CH3` fragment) | *N*-(3-methoxyphenyl)triflamide | `23274414` | `23384-33-0` | 255.22 | 3.1 | 63.8 | **1** (RR Scientific) | `COC1=CC=CC(=C1)NS(=O)(=O)C(F)(F)F` |
| **NC** | **Negative Control** (`-SO2CF3` deleted → `-NH2`) | 3-(quinolin-2-ylmethoxy)aniline | `13688376` | `105326-65-6` | 250.29 | 3.0 | 48.1 | **11** (Mcule, Molport, Specs, Chem-Space) | `C1=CC=C2C(=C1)C=CC(=N2)COC3=CC=CC(=C3)N` |

*(Note: All CIDs, CAS numbers, physicochemical descriptors, SMILES, and vendor counts above were verified directly against PubChem PUG-REST / PUG-View.)*

---

## 3. Testable SAR & Potency-Cliff Hypotheses

1. **Primary Polar-Anchor Cliff (`NC: CID 13688376` vs `1: CID 60539`)**:
   - **Structural perturbation**: Complete excision of the `-SO2CF3` moiety converts the strongly acidic trifluoromethanesulfonanilide (`-NHSO2CF3`, `1` HBD / `S=O` acceptors, ionized/strongly polarized at physiological pH) into a neutral primary aniline (`-NH2`), while preserving the entire `3-(quinolin-2-ylmethoxy)phenyl` core.
   - **Predicted outcome**: **>100-fold potency loss** (complete ablation of 15-PGDH inhibition / loss of thermal stabilization) because the polar clamp engaging `GLN148_A` / `GLN147_A` / `ASN95_A` and `GLY184_A` depends critically on the acidic sulfonimidate/sulfonamide oxygen-NH triad.

2. **Quinoline Nitrogen Vector Test (`P: CID 14548131` vs `1: CID 60539`)**:
   - **Structural perturbation**: Shifts quinoline N1 from the 3-substituted isomer (`CHEMBL17809`) to the 2-substituted isomer (Ritolukast, `CID 60539`), placing N1 *ortho* to the `-CH2O-` linker without changing MW (`382.4`), TPSA (`76.7` Å²), or warhead acidity.
   - **Predicted outcome**: If quinoline N1 makes a directional H-bond with `ASN95_A` or a bridging water near `ALA140_A`/`GLY184_A`, `CID 60539` will show a **5–30x potency cliff** relative to `CHEMBL17809`; conversely, comparable potency (`<=3x`) proves the quinoline acts primarily as a hydrophobic spacer in the `LEU139_A`/`ALA140_A`/`ILE190_A`/`LEU191_A`/`ILE194_A`/`ILE210_A` cleft and immediately unlocks commercial `2-quinolyl` SAR.

3. **Acidic Warhead Geometry & Reach (`1: CID 60539` vs `2: CID 128355`, `3: CID 129968`, `4: CID 9888588`)**:
   - **Structural perturbation**: Replaces the compact tetrahedral `-NHSO2CF3` with (a) a planar *ortho*-benzoate (`SR 2640`, `CID 128355`), (b) a flexible 3-carbon-extended tetrazole (`RG 7152`, `CID 129968`), or (c) a sterically encumbered `gem`-diethyl succinamate + `7-F` quinoline (`CGP 57698`, `CID 9888588`).
   - **Predicted outcome**: If the `GLN148_A`/`GLY184_A` subpocket requires the tetrahedral `S(=O)2` H-bond acceptor geometry and compact `-CF3` dipole, **Analogs 2–4** will show graded attenuation (**4 > 2/3** or **2 > 3** depending on whether the `C(Et)2` group clashes with `ILE190_A`/`ILE210_A`). Retained potency in `CID 128355` or `CID 129968` would demonstrate that an anionic headgroup (benzoate/tetrazole) suffices and would eliminate the metabolically/physicochemically reactive triflamide.

4. **Hydrophobic Cleft Contribution (`5: CID 23274414` vs `1: CID 60539`)**:
   - **Structural perturbation**: Truncates the quinolin-2-ylmethyl ring to a methyl group (`-CH3`), isolating the `3-alkoxyphenyl-triflamide` pharmacophore.
   - **Predicted outcome**: **>=30–100x loss in affinity**, quantifying the binding free-energy contribution (`ΔΔG`) from burying the quinoline bicycle into the `LEU139_A`/`ALA140_A`/`ILE190_A`/`LEU191_A`/`ILE194_A`/`ILE210_A` hydrophobic wall.

## 4. Recommended Assay Cascade
1. **Primary biochemical screen**: NAD+-dependent 15-PGDH enzymatic inhibition (10-point dose-response, 0.01–100 µM) across all 6 commercial compounds (`CIDs 60539, 128355, 129968, 9888588, 23274414, 13688376`).
2. **Orthogonal target engagement**: Differential scanning fluorimetry (DSF `ΔTm` ± NAD+) to verify non-promiscuous, cofactor-pocket-dependent stabilization vs. `CID 13688376` negative control.
3. **Go/No-Go gate**: If `CID 60539` (Ritolukast) or `CID 128355` achieves sub-µM `IC50` with `>=10x` separation over `CID 13688376` and `CID 23274414`, prioritize custom synthesis of `CHEMBL17809` (`CID 14548131`) alongside `quinolin-3-yl` mesylamide and `naphthalen-2-yl` matched pairs.