<!-- task_key=sar_panel:15pgdh_CHEMBL583284 | type=sar_panel | verdict=SAR_PANEL_READY | by=@MrZaow (gemini-flash) -->

## SAR Follow-Up Panel: `CHEMBL583284` on 15-PGDH

**Parent Hit:** `CHEMBL583284` | **PubChem CID:** `24178187` | **IUPAC:** `5-fluoro-2-methoxy-N-quinolin-3-ylbenzenesulfonamide`  
**SMILES:** `COC1=C(C=C(C=C1)F)S(=O)(=O)NC2=CC3=CC=CC=C3N=C2`  
**Properties:** MW `332.4` | XLogP `2.8` | HBD `1` | HBA `6` | TPSA `76.7 Å²` | RotBonds `4`  
**Docking / MD:** `-9.776 kcal/mol` (`STABLE_BINDER`) | **Pocket Residues:** `ALA140_A`, `ASN95_A`, `GLN148_A`, `GLY184_A`, `ILE190_A`, `ILE194_A`, `LEU139_A`, `MET143_A`, `MET213_A`, `NAD301_A`  
**Public Bioactivity Baseline:** 0 clinical trials, 0 PubMed hits; 3 ChEMBL records (`IC50 > 10,000 nM` against TNAP [`CHEMBL5979`] and GAPDH [`CHEMBL2284`]).

---

### Commercially Purchasable Matched Analog Panel (5 Analogs + 1 Negative Control)

| Role | PubChem CID | CAS | Catalog / ChEMBL IDs | Chemical Modification vs Parent | SMILES | MW / XLogP | HBD / HBA / TPSA | Primary SAR Question |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **Parent** | `24178187` | — | `CHEMBL583284`, `MLS-0202011.0001` | `5-F, 2-OMe`, `quinolin-3-yl` | `COC1=C(C=C(C=C1)F)S(=O)(=O)NC2=CC3=CC=CC=C3N=C2` | `332.4` / `2.8` | `1` / `6` / `76.7` | Reference hit (`-9.776 kcal/mol`) |
| **Analog 1** | `4679684` | `1024346-65-3` | `CHEMBL1569928`, `Z1724000893`, `AKOS015857236` | `5-F` → `5-Cl` | `COC1=C(C=C(C=C1)Cl)S(=O)(=O)NC2=CC3=CC=CC=C3N=C2` | `348.8` / `3.3` | `1` / `5` / `76.7` | Steric/lipophilic packing of C5 halogen in `LEU139`/`MET143`/`ILE190` subpocket |
| **Analog 2** | `2931238` | `496014-13-2` | `CHEMBL567850` (`ML028` / `TNAP-IN-1`), `GLXC-02330` | `5-F` → `5-OMe` | `COC1=CC(=C(C=C1)OC)S(=O)(=O)NC2=CC3=CC=CC=C3N=C2` | `344.4` / `2.7` | `1` / `6` / `85.9` | Polar bulk tolerance at C5 + TNAP (`CHEMBL5979`) selectivity counter-screen |
| **Analog 3** | `16654698` | `302956-29-2` | `CHEMBL1596697`, `Z237649684`, `AKOS015857190` | `2-OMe, 5-F` → `2-Cl, 5-Cl` (paired w/ Analog 1) | `C1=CC=C2C(=C1)C=C(C=N2)NS(=O)(=O)C3=C(C=CC(=C3)Cl)Cl` | `353.2` / `4.0` | `1` / `4` / `67.4` | Role of ortho `2-OMe` HBA vs ortho steric dihedral twist |
| **Analog 4** | `66485953` | `1374683-58-5` | `CHEMBL5934405`, `Z1724000881`, `AKOS015857258` | `5-F` → `4-Me` (`2-OMe` retained) | `CC1=CC(=C(C=C1)S(=O)(=O)NC2=CC3=CC=CC=C3N=C2)OC` | `328.4` / `3.0` | `1` / `5` / `76.7` | C4 vs C5 vector shift and necessity of C5 electron-withdrawing group |
| **Analog 5** | `16654595` | `893669-16-4` | `CHEMBL568090`, `AKOS005140358`, `ST51069538` | `quinolin-3-yl` → `pyridin-3-yl` | `COC1=C(C=C(C=C1)F)S(=O)(=O)NC2=CN=CC=C2` | `282.3` / `1.4` | `1` / `6` / `76.7` | Contribution of fused quinoline benzo ring to hydrophobic pocket affinity |
| **Neg. Control** | `976448` | `695173-90-1` | `CHEMBL1731166`, `Z57705338`, `AKOS002285660` | `quinolin-3-yl` → `naphthalen-2-yl` (`N` → `CH`) | `COC1=C(C=C(C=C1)F)S(=O)(=O)NC2=CC3=CC=CC=C3C=C2` | `331.4` / `3.8` | `1` / `5` / `63.8` | Ablates quinoline N1 H-bond acceptor at identical steric footprint |

---

### Testable SAR & Potency-Cliff Hypotheses

1. **Primary Potency Cliff (`CID 976448` Negative Control, `N` → `CH` Isostere):**  
   Replacing the quinoline ring nitrogen with a `CH` (`naphthalen-2-yl`, `CID 976448`) preserves the exact bicyclic geometry and `5-fluoro-2-methoxybenzenesulfonamide` warhead (`MW 331.4` vs `332.4`), but removes the lone-pair H-bond acceptor (`HBA 5` vs `6`, `TPSA` drops `76.7 → 63.8 Å²`). In the 15-PGDH active site (`ASN95_A`, `GLN148_A`, `GLY184_A`, `NAD301_A`), the quinoline N1 and sulfonamide linker anchor the polar face of the ligand near `GLN148_A`/`ASN95_A` and the `NAD301_A` cofactor interface. **Prediction:** `CID 976448` will exhibit a **≥10–50× potency cliff** (loss of biochemical 15-PGDH inhibition and/or loss of DSF thermal shift) despite higher lipophilicity (`XLogP 3.8`), confirming that directional H-bonding—not nonspecific hydrophobicity—drives `STABLE_BINDER` engagement.

2. **Hydrophobic Anchor Truncation (`CID 16654595`, Quinoline → 3-Pyridine):**  
   Retaining the `5-fluoro-2-methoxybenzenesulfonamide` and pyridine N1 while deleting the fused benzene ring (`CID 16654595`, `MW 282.3`, `XLogP 1.4`) isolates the energetic contribution of π/hydrophobic contacts along `LEU139_A`, `ALA140_A`, `MET143_A`, `ILE190_A`, `ILE194_A`, and `MET213_A`. **Prediction:** Retained but weakened micromolar potency (or maintained LE) if the polar anchor dominates; a >20× drop flags the fused aryl ring as indispensable for productive pocket occupancy.

3. **Ortho-Methoxy & C5/C4 Benzenesulfonamide Vector Scan (`CID 4679684`, `CID 2931238`, `CID 16654698`, `CID 66485953`):**  
   - **Matched Pair (`CID 4679684` [`2-OMe, 5-Cl`] vs `CID 16654698` [`2-Cl, 5-Cl`]):** Directly tests whether the `2-OMe` oxygen participates in an H-bond (e.g., with `ASN95_A`/`GLY184_A` backbone or `NAD301_A` ribose) or merely acts as an ortho steric clamp orienting the sulfonamide. Loss of activity in `CID 16654698` implicates a direct `2-OMe` H-bond; equipotency supports an ortho conformational effect.  
   - **C5 vs C4 Steric/Electronic Probe (`CID 4679684`, `CID 2931238`, `CID 66485953`):** Compares `5-F` (`332.4`) against `5-Cl` (`348.8`), polar `5-OMe` (`344.4`), and regioisomeric `4-Me` (`328.4`). Because `CID 2931238` (`ML028`/`TNAP-IN-1`) is a known TNAP inhibitor whereas `CHEMBL583284` (`5-F`) has `IC50 > 10,000 nM` on TNAP (`CHEMBL5979`), running a **15-PGDH primary assay + TNAP counter-screen** on this panel will establish whether `5-F` / `5-Cl` achieves clean selectivity over TNAP while retaining 15-PGDH potency.

---

### Recommended Assay Cascade
1. **Primary:** Dose–response 15-PGDH [NAD+] enzymatic assay (0.01–50 µM, 8-point) for all 7 compounds (`24178187` + 6 panel analogs).
2. **Orthogonal Biophysical:** Differential Scanning Fluorimetry (DSF / thermal shift ± NAD+) on `24178187` vs `976448` (Neg. Control) and `16654595` (truncated core) to verify direct cofactor-pocket binding.
3. **Selectivity Counter-Screen:** TNAP (`CHEMBL5979`) inhibition check comparing `24178187` (`5-F`), `4679684` (`5-Cl`), and `2931238` (`5-OMe`, positive TNAP control).