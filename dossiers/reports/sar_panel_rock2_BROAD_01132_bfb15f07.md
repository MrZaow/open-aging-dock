<!-- task_key=sar_panel:rock2_BROAD_01132 | type=sar_panel | verdict=SAR_PANEL_READY | by=@MrZaow (gemini-flash) -->

# Tier 8 SAR Panel: Cipargamin (`BROAD_01132`) vs. ROCK2

## 1. Parent Anchor & Pocket Context
- **Candidate**: Cipargamin (`NITD609` / `KAE609`, PubChem `CID 44469321`, CAS `1193314-23-6` / `1252008-89-1`), Phase 2 clinical antimalarial (5 Phase 2 trials including `NCT04675931`, `NCT05750628`, `NCT07811882`), zero rotatable bonds, `MW 390.2`, `XLogP 3.9`, `HBD 3`, `HBA 3`.
- **Docking & MD Profile**: Consensus score **-10.971 kcal/mol**, `STABLE_BINDER` in **Rho-associated protein kinase 2 (ROCK2)**.
- **Contacted ATP-Site Residues**:
  - **Hinge**: `GLU170_A` (canonical kinase hinge H-bond partner for the oxindole lactam `NH/C=O` pharmacophore).
  - **Gly-rich P-loop / Lipophilic Floor**: `ILE98_A`, `GLY99_A`, `ARG100_A`, `GLY101_A`, `GLY104_A`, `GLU105_A`, `ALA119_A`.
  - **Catalytic / DFG Polar Network**: `ASP218_A`, `ASP232_A` (oriented toward the tetrahydro-$\beta$-carboline secondary amine `N2'-H` and indole `NH`).

---

## 2. Commercially Purchasable Matched SAR Panel

All analogs below are verified in PubChem (`Chemical Vendors` present) with exact CAS numbers and SMILES.

| Role | Compound / Alias | PubChem CID | CAS | MW | XLogP | HBD / HBA | Structural Delta vs. Cipargamin | SMILES |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **Parent** | **Cipargamin** (`NITD609`) | `44469321` | `1193314-23-6` | 390.2 | 3.9 | 3 / 3 | Reference `(1'R,3'S)` 5,7'-diCl, 6'-F, 3'-Me spiroindolone | `C[C@H]1Cc2c([nH]c3cc(Cl)c(F)cc23)[C@@]2(N1)C(=O)Nc1ccc(Cl)cc12` |
| **Analog 1** | **NITD-246** | `46179405` | `1193314-71-4` | 373.8 | 3.4 | 3 / 4 | `7'-Cl -> 7'-F` on indole; retains `(1'R,3'S)`, 3'-Me, 5-Cl | `C[C@H]1CC2=C([C@]3(N1)C4=C(C=CC(=C4)Cl)NC3=O)NC5=CC(=C(C=C25)F)F` |
| **Analog 2** | **NITD-261** | `46179404` | `1193314-21-4` | 337.8 | 3.2 | 3 / 2 | `des-6'-F, des-7'-Cl` on indole; retains `(1'R,3'S)`, 3'-Me, 5-Cl | `C[C@H]1CC2=C([C@]3(N1)C4=C(C=CC(=C4)Cl)NC3=O)NC5=CC=CC=C25` |
| **Analog 3** | **GNF-Pf-4924** | `2983305` | `838598-75-7` | 368.2 | 2.8 | 3 / 2 | `5-Cl -> 5-Br` on oxindole; `des-3'-Me`, `des-6'-F/7'-Cl` | `C1CNC2(C3=C(C=CC(=C3)Br)NC2=O)C4=C1C5=CC=CC=C5N4` |
| **Analog 4** | **Core Spiroindolone** | `3159878` | `796887-09-7` | 289.3 | 2.2 | 3 / 2 | Unsubstituted core (`des-5-Cl`, `des-6'-F/7'-Cl`, `des-3'-Me`) | `C1CNC2(C3=CC=CC=C3NC2=O)C4=C1C5=CC=CC=C5N4` |
| **Analog 5** | **NITD-609 Enantiomer** | `44251608` | `1193314-24-7` | 390.2 | 3.9 | 3 / 3 | `(1'S,3'R)` chiral antipode (identical 2D connectivity) | `C[C@@H]1CC2=C([C@@]3(N1)C4=C(C=CC(=C4)Cl)NC3=O)NC5=CC(=C(C=C25)F)Cl` |
| **Negative Control** | **1'-Methyl-spiroindolone** | `667055` | `777872-03-4` | 303.4 | 2.3 | **2** / 2 | **Oxindole `N1-H -> N1-Me`** (matched pair to Analog 4 `CID 3159878`) | `CN1C2=CC=CC=C2C3(C1=O)C4=C(CCN3)C5=CC=CC=C5N4` |

*(Backup racemate of parent: `CID 46867515`, CAS `1193314-69-0`, MW `390.2`, if chiral-pure resupply lags.)*

---

## 3. Testable SAR & Potency-Cliff Hypotheses

1. **Primary Potency Cliff — Oxindole Lactam `N-H` Deletion (`CID 3159878` vs. Negative Control `CID 667055`)**:
   - **Hypothesis**: The oxindole lactam `NH/C=O` motif forms the primary bidentate/anchor hydrogen bond with the ROCK2 hinge backbone (`GLU170_A`) or polar catalytic network (`ASP218_A` / `ASP232_A`). N-methylation (`CID 667055`, `HBD 3 -> 2`) eliminates the donor proton and projects a methyl steric clash into the `GLU170_A` hinge wall, predicting a **>20–50× potency cliff** (complete loss of sub-micromolar ROCK2 inhibition) relative to the matched unsubstituted core `CID 3159878`.
2. **3D Spiro-Quaternary Chiral Recognition (`CID 44469321` vs. `CID 44251608`)**:
   - **Hypothesis**: Because the spiroindolone scaffold has `0` rotatable bonds, the `(1'R,3'S)` configuration locks the orthogonal plane between the oxindole (`GLU170_A` vector) and the tetrahydro-$\beta$-carboline (`ILE98_A`–`GLU105_A` P-loop / `ASP232_A` salt-bridge-adjacent amine). Inverting both stereocenters in `CID 44251608` misaligns the `(3'R)`-methyl and halogens into the P-loop (`GLY99_A`–`GLY104_A`), predicting a steep **eudismic ratio (>10–30×)** despite identical `MW` and `XLogP`.
3. **Indole Halogenation & Lipophilic Subpocket Packing (`CID 44469321` -> `46179405` -> `46179404`)**:
   - **Hypothesis**: Swapping `7'-Cl -> 7'-F` (`NITD-246`, `CID 46179405`) tests whether a halogen bond or tight lipophilic fill against `ALA119_A` / `ILE98_A` drives affinity versus simple electron withdrawal (`XLogP` drops `3.9 -> 3.4`). Complete removal of the indole halogens (`NITD-261`, `CID 46179404`) quantifies the entropic/van der Waals gain from the `6'-F,7'-Cl` pair, while `GNF-Pf-4924` (`CID 2983305`, `5-Br` oxindole, `des-3'-Me`) probes tolerance for a heavier halogen at the oxindole 5-position and the necessity of `3'-Me` conformational pre-organization.

---

## 4. Recommended Assay Cascade
1. **Tier 1 Biochemical ROCK2 Kinase Assay** (ADP-Glo or TR-FRET, 10-point dose-response at $K_m$ ATP, plus `1 mM` ATP shift for `CID 44469321` vs. `CID 667055` and `CID 44251608` to confirm ATP-competitive hinge engagement).
2. **Tier 2 Selectivity Counter-Screen**: ROCK1 vs. ROCK2 (`IC50` ratio) + *P. falciparum* ATP4 reference check to verify whether `CID 667055` and `CID 44251608` decouple ROCK2 activity from antimalarial scaffold properties.