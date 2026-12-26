<!-- task_key=sar_panel:nlrp3_CHEMBL21401 | type=sar_panel | verdict=SAR_PANEL_READY | by=@MrZaow (gemini-flash) -->

# SAR Analog Panel: CHEMBL21401 on NLRP3 NACHT Domain

## 1. Parent Scaffold & Binding Context
- **Parent:** `CHEMBL21401` | **PubChem CID:** `10385788` | **MW:** 391.5 | **XLogP:** 2.8 | **HBD/HBA:** 0 / 4
- **SMILES:** `CC(=O)C1(c2cccc(OCc3ccc4c(ccc(=O)n4C)c3)c2)CCOCC1`
- **Docking & MD:** Consensus `-9.258 kcal/mol` (`STABLE_BINDER`) in the NLRP3 NACHT allosteric pocket (`ALA227_A`, `ALA228_A`, `ARG578_A`, `GLN624_A`, `GLU629_A`, `ILE411_A`, `LEU628_A`, `MET408_A`, `PHE575_A`, `PRO352_A`).
- **Known Bioactivity (ChEMBL):** Potent non-redox 5-lipoxygenase (`CHEMBL215`) inhibitor (`IC50 = 100.0 nM`, `pChEMBL = 7.00`), placing it directly in the Zeneca/AstraZeneca 4-substituted-tetrahydropyran (`THP`) / `1-methylquinolin-2(1H)-one` chemotype.

Because the parent itself lacks catalog vendor listings in PubChem (`vendor=False`), we assembled **5 commercially purchasable close analogs** from the same 5-LOX THP/lactam series plus **1 matched negative-control analog** that ablates the polar quinolinone contact while preserving 5-LOX activity as a pathway specificity control.

## 2. Commercially Purchasable SAR Analog Panel

| Role | Compound | PubChem CID | CAS | MW | XLogP | HBD/HBA | Key Structural Perturbation vs. Parent | Confirmed Vendors | SMILES |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **Parent** | `CHEMBL21401` | `10385788` | — | 391.5 | 2.8 | 0 / 4 | `1-Me-quinolin-2-one` + `CH2O-Ph` + `4-Ac-THP` | ChEMBL / Patent only | `CC(=O)C1(CCOCC1)C2=CC(=CC=C2)OCC3=CC4=C(C=C3)N(C(=O)C=C4)C` |
| **Analog 1** | `ZD-2138` (`CHEMBL20403`) | `132306` | `140841-32-3` | 397.4 | 2.9 | 0 / 5 | THP C4 `-COCH3` → `-OCH3`; central Ph `5-F` | MedChemExpress, TargetMol, Sigma-Aldrich, BLD Pharm | `CN1C2=C(C=CC1=O)C=C(C=C2)COC3=CC(=CC(=C3)C4(CCOCC4)OC)F` |
| **Analog 2** | `ZM 230487` (`CHEMBL459236`) | `132998` | `155944-23-3` | 411.5 | 3.3 | 0 / 5 | Quinolinone `N1-Me` → `N1-Et` (matched to `ZD-2138`) | MedChemExpress, TargetMol, BOC Sciences, Ambinter | `CCN1C2=C(C=CC1=O)C=C(C=C2)COC3=CC(=CC(=C3)C4(CCOCC4)OC)F` |
| **Analog 3** | `ZD-4407` | `9929535` | `166882-70-8` | 375.5 | 2.8 | 1 / 5 | THP C4 `-COCH3` → `(2S,4R)-4-OH-2-Me-THP`; `1-Me-oxindole-S-thiophene` | MedChemExpress, TargetMol, BOC Sciences, AbaChemScene | `C[C@H]1C[C@](CCO1)(C2=CSC(=C2)SC3=CC4=C(C=C3)N(C(=O)C4)C)O` |
| **Analog 4** | `CJ-13610` | `9821945` | `179420-17-8` | 393.5 | 3.2 | 1 / 4 | THP C4 `-COCH3` → `-CONH2`; `2-Me-imidazol-1-yl-Ph-S` headgroup | Sigma-Aldrich, BLD Pharm, MolPort, Cayman | `CC1=NC=CN1C2=CC=C(C=C2)SC3=CC=CC(=C3)C4(CCOCC4)C(=O)N` |
| **Analog 5** | `PF-4191834` | `24986635` | `1029317-21-2` | 393.5 | 3.0 | 1 / 4 | Matched `CJ-13610` isomer: `1-Me-pyrazol-5-yl` headgroup | Sigma-Aldrich, MedChemExpress, AbaChemScene, MolPort | `CN1C(=CC=N1)C2=CC=C(C=C2)SC3=CC=CC(=C3)C4(CCOCC4)C(=O)N` |
| **Negative Control** | `ICI-211965` (`CHEMBL423835`) | `164272` | `129424-08-4` | 389.5 | 5.8 | 0 / 4 | Polar `1-Me-quinolin-2-one` → lipophilic `2-naphthyl`; THP → acyclic `1-OMe-1-(thiazol-2-yl)propyl` | MedChemExpress, BOC Sciences, Angene, AbaChemScene | `CCC(C1=CC(=CC=C1)OCC2=CC3=CC=CC=C3C=C2)(C4=NC=CS4)OC` |

## 3. SAR Vector Breakdown & Predicted Potency-Cliff Hypothesis

### Structural Mapping to the NLRP3 NACHT Pocket
1. **Lactam Headgroup (`1-methylquinolin-2(1H)-one`) → Walker A / Basic Anchoring Zone (`ALA227_A`, `ALA228_A`, `ARG578_A`):** The planar bicyclic lactam positions a strongly polarized carbonyl oxygen (`C=O`) to accept H-bonds from the Walker A backbone amides (`ALA227_A`/`ALA228_A`) or the `ARG578_A` guanidinium, while the `N1-Me` vector abuts the hydrophobic wall (`MET408_A`, `ILE411_A`, `PRO352_A`).
2. **Central `3-phenoxymethyl` Bridge → Hydrophobic Sub-pocket (`PHE575_A`, `LEU628_A`):** Orients the two termini across the NACHT subdomain cleft while stacking against `PHE575_A`.
3. **THP C4 Acetyl (`-C(=O)CH3`) → Polar/Electrostatic Cleft (`GLN624_A`, `GLU629_A`):** The tetrahydropyran ring projects the C4 ketone carbonyl and ring ether oxygen toward `GLN624_A`/`GLU629_A`.

### Testable Potency-Cliff Hypotheses
- **H1 — Polar Lactam Ablation Cliff (`ZD-2138` vs. `ICI-211965`):** Replacing the `1-methylquinolin-2(1H)-one` lactam with a non-polar `2-naphthyl` ring and opening the THP warhead into an acyclic `1-OMe-1-(thiazol-2-yl)propyl` group (`ICI-211965`, `CID 164272`, XLogP 5.8 vs 2.8–2.9) removes the essential Walker A / `ARG578_A` H-bond acceptor and increases desolvation penalty. **Prediction:** `ICI-211965` will suffer a **≥20–50-fold potency cliff** (or loss of direct NLRP3 NACHT binding in SPR/nanoDSF) relative to `ZD-2138` (`CID 132306`). Because `ICI-211965` retains potent 5-LOX inhibition, any residual cellular IL-1β activity shared by `ICI-211965` and `ZD-2138` can be cleanly attributed to 5-LOX rather than direct NLRP3 NACHT occupancy.
- **H2 — N1-Alkyl Steric Tolerance (`ZD-2138` vs. `ZM 230487`):** Extending `N1-Me` (`ZD-2138`) to `N1-Et` (`ZM 230487`, `CID 132998`) directly tests whether the pocket near `MET408_A`/`PRO352_A`/`ILE411_A` tolerates extra steric bulk at the lactam nitrogen; a sharp drop in `ZM 230487` pinpoints a tight steric ceiling around `N1`.
- **H3 — THP C4 H-Bond Acceptor vs. Donor Tuning (`ZD-2138` vs. `ZD-4407`, `CJ-13610`, `PF-4191834`):**
  - `ZD-2138` tests whether a C4 `-OCH3` ether HBA (plus meta-F on the central phenyl) suffices when the parent C4 acetyl carbonyl is removed.
  - `ZD-4407` (`4-OH` THP, HBD=1) and the matched pair `CJ-13610` / `PF-4191834` (`4-CONH2` THP, HBD=1) introduce an explicit H-bond donor at THP C4 positioned to form a direct salt-bridge-adjacent H-bond with `GLU629_A` carboxylate or `GLN624_A` sidechain. **Prediction:** If `GLU629_A` is productively engaged by the C4 position, `4-CONH2`/`4-OH` analogs will maintain or improve NLRP3 affinity despite headgroup variation, whereas `PF-4191834` vs. `CJ-13610` isolates the required distal HBA dipole orientation (`1-Me-pyrazol-5-yl` vs. `2-Me-imidazol-1-yl`).

## 4. Recommended Assay Cascade
1. **Direct Target Engagement (Cell-Free):** Purify recombinant human NLRP3 NACHT (ADP-bound) and run **SPR** or **TR-FRET (MCC950/NP3-146 probe displacement)** + **nanoDSF** across all 6 compounds (`10 nM–30 µM` 8-point dose–response) to quantify `Kd`/`IC50` shifts cleanly without 5-LOX interference.
2. **Cellular Inflammasome Specificity:** Test in LPS + nigericin-stimulated human THP-1 / primary monocytes (`IL-1β` release and ASC speck formation) alongside a **Zileuton** (unrelated 5-LOX inhibitor) and **`ICI-211965`** control arm to confirm NLRP3-dependent vs. leukotriene-dependent pharmacology.