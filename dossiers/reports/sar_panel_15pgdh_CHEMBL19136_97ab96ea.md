<!-- task_key=sar_panel:15pgdh_CHEMBL19136 | type=sar_panel | verdict=SAR_PANEL_READY | by=@MrZaow (gemini-flash) -->

## Tier 8 SAR Panel: `15pgdh_CHEMBL19136` (15-PGDH)

### 1. Parent Scaffold & Binding Context
- **Parent**: `CHEMBL19136` (PubChem CID `9948863`, `2-[4-(1H-tetrazol-5-ylmethyl)phenoxymethyl]quinoline`)
- **SMILES**: `c1ccc2nc(COc3ccc(Cc4nnn[nH]4)cc3)ccc2c1` (MW `317.3`, XLogP `3.2`, TPSA `76.6 Å²`, HBD `1`, HBA `5`)
- **MD / Docking Profile**: Consensus `-10.362 kcal/mol` (`STABLE_BINDER`) engaging catalytic/cofactor-adjacent **`GLN148_A, NAD302_A`** and hydrophobic channel residues **`LEU139_A, ALA140_A, MET143_A, PRO183_A, GLY184_A, PHE185_A, LEU191_A, ILE194_A`**.
- **Known Pharmacology Risk**: Classical CysLT receptor antagonist pharmacophore (`CHEMBL5645` CysLT1 `Ki = 275.0 nM`, `pChEMBL = 6.56`; `CHEMBL2094254` `IC50 = 1000.0 nM`, `pChEMBL = 6.00`); 0 clinical trials and 0 PubMed hits linking this chemotype to 15-PGDH.

---

### 2. Matched Commercially Purchasable SAR Panel (5 Analogs + 1 Negative Control)

| Role | Name / ChEMBL ID | PubChem CID | CAS | SMILES | Key Props (MW / XLogP / TPSA / HBD) | Verified Vendors (PubChem) | Structural Perturbation vs Parent |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **Parent** | `CHEMBL19136` | `9948863` | — | `C1=CC=C2C(=C1)C=CC(=N2)COC3=CC=C(C=C3)CC4=NNN=N4` | `317.3 / 3.2 / 76.6 / 1` | — | *para*-`-CH2-tetrazole` acidic head on `2-(quinolin-2-ylmethoxy)phenyl` core |
| **Analog 1** (Bioisostere) | `4-(quinolin-2-ylmethoxy)benzoic acid` (`CHEMBL5202995`) | `9838552` | `123724-16-3` | `C1=CC=C2C(=C1)C=CC(=N2)COC3=CC=C(C=C3)C(=O)O` | `279.29 / 3.2 / 59.4 / 1` | 18 (Molport, Mcule, AK Scientific, Angene, Aurum) | `-CH2-tetrazole` → direct `-COOH` (1-atom contraction; carboxylate bioisostere) |
| **Analog 2** (Vector shift) | `3-(2-quinolinylmethoxy)benzoic acid` (`CHEMBL5169385`) | `14774173` | `107813-86-5` | `C1=CC=C2C(=C1)C=CC(=N2)COC3=CC=CC(=C3)C(=O)O` | `279.29 / 3.2 / 59.4 / 1` | 7 (Molport, Mcule, MedChemExpress, Angene, A2B Chem) | *para* → *meta* `-COOH` positional isomer (probes exit-vector angle) |
| **Analog 3** (Distance + steric) | `Veliflapon` (`CHEMBL88712`) | `123723` | `128253-31-6` | `C1CCC(C1)C(C2=CC=C(C=C2)OCC3=NC4=CC=CC=C4C=C3)C(=O)O` | `361.4 / 5.4 / 59.4 / 1` | 17 (Sigma-Aldrich, Molport, BOC Sciences, AA BLOCKS) | `-CH2-tetrazole` → `-CH(cyclopentyl)-COOH` (preserves 2-atom reach + α-lipophilicity) |
| **Analog 4** (Linker length) | `RG 7152` (`CHEMBL418551`) | `129968` | `107813-63-8` | `C1=CC=C2C(=C1)C=CC(=N2)COC3=CC=CC(=C3)OCCCC4=NNN=N4` | `361.4 / 3.6 / 85.8 / 1` | 8 (MedChemExpress, Molport, Mcule, AbaChemScene, A2B Chem) | *meta*-`-O(CH2)3-tetrazole` (retains tetrazole warhead with flexible 4-atom tether) |
| **Analog 5** (Pocket depth) | `CHEMBL18518` | `129044` | `120128-20-3` | `C1=CC=C2C(=C1)C=CC(=N2)COC3=CC=C(C=C3)OCC4=CC=CC=C4CC5=NNN=N5` | `423.5 / 4.7 / 85.8 / 1` | 13 (MedChemExpress, Molport, AA BLOCKS, AbaChemScene) | *para*-`-OCH2-(o-C6H4)-CH2-tetrazole` (extended rigid phenyl-ether spacer) |
| **Neg. Control** (Polar block) | `Methyl 4-(2-quinolinylmethoxy)benzoate` (`CHEMBL5205902`) | `19934817` | `137426-86-9` | `COC(=O)C1=CC=C(C=C1)OCC2=NC3=CC=CC=C3C=C2` | `293.3 / 3.5 / 48.4 / 0` | 7 (Matrix Scientific, BLD Pharm, AA BLOCKS, A2B Chem, Mcule) | Methyl ester cap of Analog 1 (`HBD 1 → 0`; neutralizes acid & adds `-OMe` steric cap) |

---

### 3. Testable SAR & Potency-Cliff Hypothesis

1. **Primary Potency Cliff (Anionic / HBD Polar Anchor at `GLN148_A` / `NAD302_A`)**:
   - **Hypothesis**: The `quinolin-2-ylmethoxy-phenyl` scaffold anchors in the hydrophobic channel (`LEU139_A, ALA140_A, MET143_A, PRO183_A, GLY184_A, PHE185_A, LEU191_A, ILE194_A`), positioning the acidic `1H-tetrazole` (`pKa ~4.5–5`, `HBD = 1`) to form a critical electrostatic/H-bond bridge with **`GLN148_A`** and/or the **`NAD302_A`** nicotinamide-phosphate region.
   - **Falsifiable Prediction**: Capping the acidic proton in **Neg. Control `CID 19934817`** (`HBD = 0`, `-COOMe`) will abolish this polar anchor and introduce a steric methyl clash, producing a **>=10-fold (expected >30-fold) potency cliff** relative to **Analog 1 (`CID 9838552`)** and parent **`CHEMBL19136`**. *(Assay note: test in purified recombinant 15-PGDH / serum-free NAD+ buffer to prevent esterase hydrolysis back to `CID 9838552`.)*
2. **Distance & Vector Sensitivity (`CID 9838552` vs `CID 14774173` vs `CID 123723` vs `CID 129968`)**:
   - **Hypothesis**: If the `GLN148_A`/`NAD302_A` contact requires strict *para* colinearity and a 2-atom benzylic spacer, **Analog 3 (`CID 123723`, Veliflapon)** will match or outperform **Analog 1 (`CID 9838552`)** (unless the α-cyclopentyl ring clashes with `LEU139_A`/`MET143_A`), whereas the *meta* shift (**Analog 2 `CID 14774173`**) will lose affinity unless rescued by the flexible `-O(CH2)3-` tether in **Analog 4 (`CID 129968`)**.
3. **Pocket Depth Ceiling (`CID 129044`)**:
   - **Hypothesis**: Adding the `-OCH2-(o-phenylene)-` bridge (**Analog 5 `CID 129044`**, MW `423.5`) tests whether the `PHE185_A–LEU191_A–ILE194_A` tunnel accommodates ~6 Å extension beyond `CHEMBL19136` or hits a steric wall.
4. **Selectivity Counter-Screen**: Run all actives in parallel against **CysLT1** (since `CHEMBL19136` has `Ki = 275 nM` and `Veliflapon`/`RG 7152` are known LT-pathway tools) to verify whether **Analog 1/2/4** separate 15-PGDH inhibition from CysLT1/FLAP activity.