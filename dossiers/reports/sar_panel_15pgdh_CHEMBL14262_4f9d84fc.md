<!-- task_key=sar_panel:15pgdh_CHEMBL14262 | type=sar_panel | verdict=SAR_PANEL_READY | by=@MrZaow (gemini-flash) -->

# Tier 8 SAR Panel: `15pgdh_CHEMBL14262` (15-PGDH)

## 1. Parent Hit & Binding-Site Context
- **Parent:** `CHEMBL14262` (PubChem **CID 54681367**), `3-(4-Methylbenzylthio)-4-hydroxy-6-phenylpyran-2-one`
- **SMILES:** `CC1=CC=C(C=C1)CSC2=C(C=C(OC2=O)C3=CC=CC=C3)O`
- **Physicochemical Profile:** MW `324.4` g/mol | XLogP `4.4` | HBD `1` | HBA `4` | TPSA `71.8` Å² | RotBonds `4`
- **15-PGDH Profile:** Consensus docking `-10.531 kcal/mol` (`STABLE_BINDER`); pocket contacts: `ALA140_A`, `GLN148_A`, `GLY184_A`, `ILE190_A`, `ILE194_A`, `LEU139_A`, `LEU191_A`, `NAD302_A`, `PHE185_A`, `PRO183_A`.
- **Known Off-Target Activity:** HIV-1 protease (`CHEMBL243`), `IC50 = 4,580.0 nM` (`pChEMBL = 5.34`).

The 4-hydroxy-6-phenyl-2H-pyran-2-one core presents an acidic C4-OH/C2=O polar pharmacophore anchored near `GLN148_A` and the `NAD302_A` cofactor interface, while the C3-(4-methylbenzylthio) and C6-phenyl substituents fill the hydrophobic substrate tunnel (`LEU139_A`, `ALA140_A`, `PRO183_A`, `GLY184_A`, `PHE185_A`, `ILE190_A`, `LEU191_A`, `ILE194_A`).

---

## 2. Commercially Purchasable SAR & Negative-Control Panel

| Role | Name & Identifiers | Verified SMILES | MW / XLogP / HBD / TPSA | Structural Delta vs. Parent | Commercial Suppliers (PubChem XRefs) | SAR / Pocket Hypothesis |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **Parent** | `3-(4-Methylbenzylthio)-4-hydroxy-6-phenylpyran-2-one` (`CHEMBL14262`; **CID 54681367**) | `CC1=CC=C(C=C1)CSC2=C(C=C(OC2=O)C3=CC=CC=C3)O` | 324.4 / 4.4 / 1 / 71.8 | Reference | — | Anchors `GLN148_A`/`NAD302_A` via C4-OH; *p*-tolylbenzylthio packs `ILE190_A`/`LEU191_A`/`ILE194_A`. |
| **Analog 1** | `3-(benzylsulfanyl)-4-hydroxy-6-phenyl-2H-pyran-2-one` (`CHEMBL14930`, `PD 150280`; **CID 54689059**) | `C1=CC=C(C=C1)CSC2=C(C=C(OC2=O)C3=CC=CC=C3)O` | 310.4 / 4.0 / 1 / 71.8 | *p*-Me → H (1-heavy-atom MMP) | ABI Chem, Chemieliva | Isolates *p*-Me hydrophobic gain in distal `ILE190_A`/`ILE194_A` pocket; improves LLE (`ΔXLogP = -0.4`). |
| **Analog 2** | `3-Benzyl-4-hydroxy-6-phenyl-pyran-2-one` (**CID 54690937**) | `C1=CC=C(C=C1)CC2=C(C=C(OC2=O)C3=CC=CC=C3)O` | 278.3 / 3.7 / 1 / 46.5 | `-S-CH2-` → `-CH2-` + *p*-Me → H | ABI Chem, Aurora Fine Chemicals, Chemieliva | Tests whether C3 thioether S-atom angle/polarizability near `PRO183_A`/`GLY184_A`/`PHE185_A` is required vs. carbon bioisostere. |
| **Analog 3** | `4-hydroxy-6-phenyl-3-(phenylsulfanyl)-2H-pyran-2-one` (`CHEMBL310487`, `PD 107067`; **CID 54689058**) | `C1=CC=C(C=C1)C2=CC(=C(C(=O)O2)SC3=CC=CC=C3)O` | 296.3 / 4.1 / 1 / 71.8 | Truncate benzylic `-CH2-` + *p*-Me → H | ABI Chem, Chemieliva | Probes pocket reach: pulls C3-phenyl ~1.5 Å inward, testing loss of distal contacts with `ILE190_A`/`ILE194_A`. |
| **Analog 4** | `4-hydroxy-6-phenyl-3-{[2-(propan-2-yl)phenyl]sulfanyl}-2H-pyran-2-one` (`CHEMBL12844`; **CID 54681318**) | `CC(C)C1=CC=CC=C1SC2=C(C=C(OC2=O)C3=CC=CC=C3)O` | 338.4 / 5.2 / 1 / 71.8 | `-S-CH2-(p-Tol)` → `-S-(2-iPr-Ph)` | ABI Chem, Chemieliva | Locks S-aryl orthogonal torsion and probes *ortho*-branched steric tolerance near `LEU139_A`/`ALA140_A`/`PHE185_A`. |
| **Analog 5** | `4-Hydroxy-3-benzylcoumarin` (`CHEMBL574145`; CAS `15074-18-7`; **CID 54686112**) | `C1=CC=C(C=C1)CC2=C(C3=CC=CC=C3OC2=O)O` | 252.26 / 2.7 / 1 / 46.5 | C6-Ph pyrone → fused coumarin + C3-Bn | ChemBridge, ASINEX, Molport | Rigid scaffold hop replacing rotating C6-Ph with fused benzo ring; tests `PHE185_A`/`PRO183_A` shape complementarity. |
| **Neg. Control** | `4-Methoxy-6-phenylpyran-2-one` (CAS `4225-45-0`; **CID 249888**) | `COC1=CC(=O)OC(=C1)C2=CC=CC=C2` | 202.21 / 2.1 / 0 / 35.5 | C4-OH → C4-OMe (`HBD: 1→0`) + C3 tail deleted | ABI Chem, ChemTik, Chemieliva, AAA Chemistry | **Polar-anchor knockout + steric cap:** ablates C4-OH donor/enolate interaction with `GLN148_A`/`NAD302_A` and removes C3 hydrophobic tail. |

---

## 3. Testable SAR & Potency-Cliff Hypothesis
1. **Primary Polar-Anchor Cliff (`CID 249888` vs. Parent / `CID 54689059`):** Capping the acidic C4-OH as a neutral C4-OMe (`HBD: 1 → 0`, `TPSA: 71.8 → 35.5 Å²`) eliminates the key hydrogen-bond/electrostatic anchor to `GLN148_A` and the `NAD302_A` nicotinamide-ribose region while introducing a methyl steric clash along the donor vector. **Prediction:** ≥30–100× potency loss (`IC50` shift to >30–100 µM) in 15-PGDH biochemical assays, confirming specific polar engagement rather than nonspecific hydrophobic partitioning.
2. **Linker-Geometry & Reach Cliff (`CID 54689059` → `CID 54690937` → `CID 54689058`):**
   - *p*-Me removal (`CID 54689059`) is predicted to cause only a modest (2–4×) potency shift while clarifying whether `ILE190_A`/`ILE194_A` require the terminal methyl.
   - Replacing `-SCH2-` with `-CH2-` (`CID 54690937`) contracts C3–aryl distance and changes the exit vector (`~100°` C–S–C vs. `~109°` C–C–C), while deleting `-CH2-` (`CID 54689058`) removes distal reach into `ILE190_A`/`LEU191_A`/`ILE194_A`. **Prediction:** A sharp (≥10×) potency drop in `CID 54689058` relative to `CID 54689059` will pinpoint the minimum hydrophobic tail length required for `STABLE_BINDER` residence.
3. **Subpocket Steric & Selectivity Cliff (`CID 54681318` & `CID 54686112`):** `CID 54681318` (*2-iPr-Ph-S-*) probes whether `PHE185_A`/`LEU139_A`/`ALA140_A` tolerate *ortho*-branching—a classic driver of HIV-1 protease affinity (`CHEMBL243`)—enabling immediate separation of 15-PGDH potency from retroviral protease off-target activity. Similarly, comparing `CID 54686112` (fused coumarin) vs. `CID 54690937` (C6-phenyl pyrone) directly tests whether the non-fused C6-phenyl vector is essential for `PRO183_A`/`PHE185_A` stacking.

### Recommended Assay Cascade
1. **Primary Screen (6-compound panel + parent):** Recombinant human 15-PGDH NAD⁺-coupled fluorescence/absorbance enzymatic IC50 (`0.05–100 µM`, 8-point curves).
2. **Orthogonal Confirmation:** Thermal shift (DSF) ± excess `NAD⁺` (`NAD302_A` cofactor-dependence check).
3. **Selectivity Counter-Screen:** HIV-1 protease (`CHEMBL243`) enzymatic IC50 to ensure `>10×` selectivity window over the parent's `4.58 µM` off-target baseline.