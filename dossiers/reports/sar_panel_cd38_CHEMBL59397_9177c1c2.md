<!-- task_key=sar_panel:cd38_CHEMBL59397 | type=sar_panel | verdict=SAR_PANEL_READY | by=@MrZaow (gemini-flash) -->

# Tier 8 SAR Panel: `cd38_CHEMBL59397` (CD38)

## 1. Parent Anchor & Pocket Context
- **Parent:** `CHEMBL59397` (`4-[4-(2-oxo-3,4-dihydroquinolin-1-yl)piperidine-1-carbonyl]benzamide`), PubChem **CID `14969530`**, MW `377.4`, XLogP `1.8`, HBD `1`, HBA `3`, TPSA `83.7 Å²`.
- **Canonical SMILES:** `NC(=O)c1ccc(C(=O)N2CCC(N3C(=O)CCc4ccccc43)CC2)cc1`
- **Docking / MD Profile:** Consensus score `-10.579 kcal/mol` (`STABLE_BINDER`) engaging CD38 active-site residues `ASP155_A`, `ASP156_A`, `GLU146_A`, `LYS129_A`, `NA7402_A`, `THR221_A`, `TRP125_A`, `TRP189_A`, and `VAL185_A`.
- **Off-Target Baseline (ChEMBL):** Weak Vasopressin V1a activity (`CHEMBL2868`, IC50 = `11,000 nM`, pChEMBL `4.96`) and inactive at V2 (`CHEMBL3766`, IC50 > `100,000 nM`); `0` clinical trials.
- **Catalog Sourcing Note:** `CID 14969530` and its direct `3,4-dihydroquinolin-2-one` literature congeners (e.g., `CID 14969528`, `14969529`, `14969533`, `14969510`, `14969532`) lack off-the-shelf vendor listings in PubChem, though the exact core amine **`1-piperidin-4-yl-3,4-dihydroquinolin-2-one`** (**CID `10728185`**, **CAS `160587-12-2`**, ZINC/Mcule/Aurora) is purchasable for 1-step amide resynthesis. All 6 compounds below have verified PubChem commercial vendor listings.

---

## 2. Matched Commercially Purchasable SAR Panel (5 Close Analogs + 1 Negative Control)

| Role | PubChem CID | CAS | Name / Structural Modification vs. Parent | MW / XLogP | Verified SMILES | PubChem Vendors | Mechanistic / Pocket Probe |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **Parent** | `14969530` | — | `CHEMBL59397` (3,4-dihydroquinolin-2-one + piperidine + 4-`CONH2` benzoyl) | `377.4` / `1.8` | `NC(=O)c1ccc(C(=O)N2CCC(N3C(=O)CCc4ccccc43)CC2)cc1` | Synthesis from `CID 10728185` | Reference anchor (`-10.579 kcal/mol`) |
| **Analog 1** | `114904` | `131631-89-5` | Exact DHQ-piperidine core; para-`CONH2` replaced by `-O(CH2)3NHAc` (OPC-21268) | `449.5` / `2.6` | `CC(=O)NCCCOC1=CC=C(C=C1)C(=O)N2CCC(CC2)N3C(=O)CCC4=CC=CC=C43` | MolPort, AKos, Aurora, ZINC | Preserves exact DHQ lactam; tests exit-vector length and `LYS129_A`/`ASP155_A` reach vs. steric clash |
| **Analog 2** | `16385895` | `924070-12-2` | Benzimidazol-2-one bioisostere (`-NH-` for `-CH2CH2-`) + para-`CN` | `346.4` / `2.8` | `C1CN(CCC1N2C3=CC=CC=C3NC2=O)C(=O)C4=CC=C(C=C4)C#N` | ZINC, AKos, Aurora, Ambinter | Tests lactam ring contraction + linear HBA-only `-CN` (deletes terminal `-NH2` donor) |
| **Analog 3** | `55440837` | — | Benzimidazol-2-one bioisostere + para-`SO2NH2` | `400.5` / `1.7` | `C1CN(CCC1N2C3=CC=CC=C3NC2=O)C(=O)C4=CC=C(C=C4)S(=O)(=O)N` | AKos | Retains terminal `-NH2` HBD + dual `S=O` HBAs; probes tetrahedral vs. planar amide geometry at `GLU146_A`/`THR221_A` |
| **Analog 4** | `51110704` | — | Benzimidazol-2-one bioisostere + para-`COOCH3` | `379.4` / `2.9` | `COC(=O)C1=CC=C(C=C1)C(=O)N2CCC(CC2)N3C4=CC=CC=C4NC3=O` | Enamine, ZINC, AKos, Aurora | Isoelectronic trigonal `C=O` acceptor retained while deleting `-NH2` HBD and capping with `-CH3` |
| **Analog 5** | `27658558` | — | Truncated warhead: `4-(piperidine-1-carbonyl)benzamide` (DHQ deleted) | `232.28` / `1.1` | `C1CCN(CC1)C(=O)C2=CC=C(C=C2)C(=O)N` | AKos | Quantifies affinity loss from removing the `TRP125_A`/`TRP189_A`/`VAL185_A` bicyclic clamp |
| **Neg. Control** | `16371048` | `923881-91-8` | Benzimidazol-2-one bioisostere + para-`CF3` | `389.4` / `4.0` | `C1CN(CCC1N2C3=CC=CC=C3NC2=O)C(=O)C4=CC=C(C=C4)C(F)(F)F` | ZINC, AKos, Aurora | **Blocks key polar contact:** removes both para-amide HBD and HBA while adding hydrophobic/fluorine steric bulk |

---

## 3. Testable SAR & Potency-Cliff Hypothesis

1. **Bipartite Pharmacophore Model:** `CHEMBL59397` spans the CD38 catalytic cleft via (i) a **hydrophobic/aromatic lactam anchor** (`3,4-dihydroquinolin-2-one`) sandwiched between `TRP125_A`, `TRP189_A`, and `VAL185_A`, and (ii) a **nicotinamide-mimetic para-benzamide warhead** (`-C(=O)NH2`) oriented by the piperidine-carbonyl spacer toward the acidic/polar triad (`GLU146_A`, `ASP155_A`, `ASP156_A`, `THR221_A`, `LYS129_A`, and `NA7402_A`).
2. **Primary Potency Cliff (Para-Amide H-Bond Donor Deletion):** Replacing the dual donor/acceptor `-C(=O)NH2` with the apolar `-CF3` negative control (`CID 16371048`, `CAS 923881-91-8`) is predicted to trigger a **>10–30-fold potency cliff (or complete loss of CD38 inhibition)** by abolishing bidentate H-bonding to `GLU146_A`/`ASP155_A`/`THR221_A` and introducing electrostatic repulsion from the electronegative fluorine shell near `ASP155_A`/`ASP156_A`.
3. **Donor vs. Acceptor Deconvolution:** Comparing `CID 55440837` (para-`SO2NH2`, retains `-NH2` HBD) against `CID 51110704` (para-`COOCH3`, HBA-only) and `CID 16385895` (para-`CN`, `CAS 924070-12-2`) directly distinguishes whether CD38 binding requires an `-NH2` H-bond donor to `GLU146_A`/`ASP155_A` or relies mainly on a carbonyl/nitrile acceptor to `THR221_A`/`LYS129_A`/`NA7402_A`.
4. **Trp-Clamp & Core Tolerance:** Truncating the bicyclic lactam (`CID 27658558`) is predicted to collapse potency due to loss of pi-stacking/hydrophobic packing with `TRP125_A`/`TRP189_A`/`VAL185_A`. Conversely, `CID 114904` (`CAS 131631-89-5`) tests whether the exact `3,4-dihydroquinolin-2-one` core tolerates a flexible 3-carbon tether at the para-position without clashing inside the pocket.
5. **Recommended Execution Order:** Order `CID 16385895`, `51110704`, `55440837`, `114904`, `27658558`, and `16371048` for CD38 enzymatic cyclase/hydrolase IC50 profiling alongside `CHEMBL59397` (1-step resynthesis from commercial `CID 10728185` + terephthalic acid monoamide), plus V1a counter-screening (`CHEMBL2868`) to monitor selectivity expansion beyond the `11 uM` baseline.