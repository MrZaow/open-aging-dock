<!-- task_key=sar_panel:maob_CHEMBL118660 | type=sar_panel | verdict=SAR_PANEL_READY | by=@MrZaow (gemini-flash) -->

# Tier 8 SAR Panel: `maob_CHEMBL118660` (Monoamine Oxidase B)

## 1. Parent Lead Profile
- **Identifier:** `CHEMBL118660` / PubChem `CID 2981363` (`BDBM50052935`)
- **IUPAC / Title:** 2-Chloro-*N*-[4-(3,4-dihydro-2*H*-quinoline-1-carbonyl)-phenyl]-benzamide
- **SMILES:** `O=C(Nc1ccc(C(=O)N2CCCc3ccccc32)cc1)c1ccccc1Cl`
- **Physicochemical Profile:** MW = 390.9 g/mol | XLogP = 4.8 | TPSA = 49.4 Å² | HBD = 1 | HBA = 2 | RotBonds = 3
- **Docking & Pocket Footprint:** Consensus score **`-12.29 kcal/mol`** across MAO-B bipartite cavity residues `LEU171_A`, `CYS172_A`, `ILE198_A`, `ILE199_A`, `GLN206_A`, `TYR326_A`, `PHE343_A`, `TYR398_A`, and `TYR435_A`.
- **Commercial Availability:** Verified active `Chemical Vendors` record on PubChem (`CID 2981363`).

---

## 2. Matched Commercially Purchasable SAR Panel (5 Close Analogs + 1 Negative Control)

All compounds below are verified in PubChem with active `Chemical Vendors` entries (and CAS / ChEMBL / ZINC cross-references where available).

| Role | Compound / Verified IDs | Structural Change vs. Parent | SMILES | MW / XLogP | TPSA (HBD/HBA) | SAR Probe & Predicted Effect |
| :--- | :--- | :--- | :--- | :---: | :---: | :--- |
| **Parent Hit** | **CID 2981363**<br>`CHEMBL118660` | *2-Cl-benzamide* + *para*-phenylene + THQ core | `C1CC2=CC=CC=C2N(C1)C(=O)C3=CC=C(C=C3)NC(=O)C4=CC=CC=C4Cl` | 390.9 / 4.8 | 49.4 (1 / 2) | Reference dual-cavity binder (`-12.29 kcal/mol`) |
| **Analog 1** *(Matched Des-Cl)* | **CID 10642000**<br>`CHEMBL333139`, `ZINC10461620` | 2-Cl → **H** (unsubstituted benzamide) | `C1CC2=CC=CC=C2N(C1)C(=O)C3=CC=C(C=C3)NC(=O)C4=CC=CC=C4` | 356.4 / 4.2 | 49.4 (1 / 2) | Quantifies ortho-Cl twist & hydrophobic/halogen contribution near `ILE198_A` / `LEU171_A` / `CYS172_A` |
| **Analog 2** *(S-Bioisostere)* | **CID 2980459**<br>`CHEMBL1388968`, `AKOS017110439` | 2-Cl-phenyl → **2-thiophenyl** | `C1CC2=CC=CC=C2N(C1)C(=O)C3=CC=C(C=C3)NC(=O)C4=CC=CS4` | 362.4 / 4.2 | 77.7 (1 / 3) | 5-membered S-aromatic ring probes `TYR398_A`/`TYR435_A`/`PHE343_A` π-stacking and tighter sub-pocket fit |
| **Analog 3** *(O-Bioisostere)* | **CID 2984025**<br>`CHEMBL118892`, `BDBM50052933` | 2-Cl-phenyl → **2-furanyl** | `C1CC2=CC=CC=C2N(C1)C(=O)C3=CC=C(C=C3)NC(=O)C4=CC=CO4` | 346.4 / 3.6 | 62.6 (1 / 3) | Matched O-heterocycle to CID 2980459; tests lower XLogP (-1.2) and extra HBA sensitivity in lipophilic tunnel |
| **Analog 4** *(Para-EWG/Steric)* | **CID 2981862**<br>`CHEMBL331647`, `BDBM50052901` | 2-Cl → **4-NO₂** | `C1CC2=CC=CC=C2N(C1)C(=O)C3=CC=C(C=C3)NC(=O)C4=CC=C(C=C4)[N+](=O)[O-]` | 401.4 / 4.0 | 95.2 (1 / 4) | Tests long-axis steric limit at pocket terminus and amide NH acidification for `GLN206_A`/`TYR326_A` H-bonding |
| **Analog 5** *(Aryl Truncation)* | **CID 669479**<br>**CAS 137979-25-0**, `CHEMBL331956`, `ZINC30071` | 2-Cl-phenyl → **CH₃** (acetamide) | `CC(=O)NC1=CC=C(C=C1)C(=O)N2CCCC3=CC=CC=C32` | 294.3 / 2.5 | 49.4 (1 / 2) | Deletes terminal aryl ring while keeping diamide HBD/HBA; isolates distal π-stacking/hydrophobic gain |
| **Negative Control** *(Meta-Kinked Isomer)* | **CID 1307424**<br>**CAS 137979-45-4**, `CHEMBL118595`, `ZINC01132687` | *para*-phenylene → ***meta*-phenylene** (isomer of CID 10642000) | `C1CC2=CC=CC=C2N(C1)C(=O)C3=CC(=CC=C3)NC(=O)C4=CC=CC=C4` | 356.4 / 4.2 | 49.4 (1 / 2) | **Blocks dual-cavity spanning & polar alignment**: ~60° kink clashes with `ILE199_A`/`TYR326_A` gate & breaks `GLN206_A` H-bond |

---

## 3. Testable SAR Hypothesis & Potency-Cliff Mechanism

### Structural Basis in MAO-B
Human MAO-B has a bipartite, ~700 Å³ hydrophobic active site split by the **`ILE199_A` / `TYR326_A` gatekeeper dyad** into an **entrance cavity** (`LEU171_A`, `CYS172_A`, `ILE198_A`, `GLN206_A`) and a **substrate aromatic cage** near FAD (`PHE343_A`, `TYR398_A`, `TYR435_A`). `CHEMBL118660` (`CID 2981363`) matches the canonical extended dual-cavity rod architecture:
1. Its **1,2,3,4-tetrahydroquinoline (THQ)** and **2-chlorobenzamide** termini occupy opposite hydrophobic/aromatic pockets (`TYR398_A`/`TYR435_A`/`PHE343_A` cage vs. `LEU171_A`/`ILE198_A` entrance).
2. The *para*-substituted **benzamide–anilide core** threads linearly past the `ILE199_A`/`TYR326_A` constriction, positioning the central secondary amide (`NH-C(=O)`, HBD=1) and tertiary THQ carbonyl to form polar H-bond contacts with **`GLN206_A`**, **`TYR326_A`**, and/or **`CYS172_A`**.

### Testable Potency-Cliff Predictions
1. **Linear-Axis Potency Cliff (`CID 1307424` vs. `CID 10642000` / `CID 2981363`):** Because `CID 1307424` (`CAS 137979-45-4`) is an exact constitutional isomer of `CID 10642000` (identical MW 356.4, XLogP 4.2, TPSA 49.4, HBD 1), any activity loss cannot be attributed to bulk properties or desolvation. Moving from *para* to *meta* introduces a ~60° molecular bend that cannot pass cleanly through the narrow `ILE199_A`–`TYR326_A` bottleneck while maintaining the `GLN206_A`/`TYR326_A` H-bond vector—predicting a **≥10–50× potency cliff** (IC₅₀ loss) relative to the linear *para* series.
2. **Distal Aryl & Ortho-Chloro Sensitivity (`CID 2981363` → `CID 10642000` → `CID 669479`):**
   - If the ortho-Cl in `CID 2981363` drives affinity via non-planar dihedral pre-organization and pocket filling near `ILE198_A`/`CYS172_A`, **CID 10642000** (des-Cl) will show a measurable (2–10×) drop in potency, while **CID 2980459** (2-thiophene) should rescue hydrophobic/π-stacking efficiency better than the more polar **CID 2984025** (2-furan, XLogP 3.6).
   - **CID 669479** (`CAS 137979-25-0`) tests whether the distal aryl ring is mandatory: loss of potency here confirms dual-cavity occupancy (both pockets required for high-affinity binding).
   - **CID 2981862** (4-NO₂) tests axial pocket length and whether a para polar substituent clashes with the `TYR398_A`/`TYR435_A` cage or outer entrance rim.

### Recommended Experimental Validation
- **Primary Assay:** Recombinant human MAO-B (and MAO-A counter-screen for selectivity, since MAO-A substitutes Ile335 for `TYR326_A`) continuous fluorometric Amplex Red / kynuramine IC₅₀ dose-response across all 7 compounds in parallel (including `CID 2981363` parent and `CID 1307424` negative control).
- **Reversibility Check:** Pre-incubation + rapid dilution/dialysis on `CID 2981363` to verify reversible non-covalent binding (ruling out spurious `CYS172_A` or FAD covalent modification).