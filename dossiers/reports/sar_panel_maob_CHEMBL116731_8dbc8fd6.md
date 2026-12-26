<!-- task_key=sar_panel:maob_CHEMBL116731 | type=sar_panel | verdict=SAR_PANEL_READY | by=@MrZaow (gemini-flash) -->

## Tier 8 SAR Panel — `maob_CHEMBL116731` (Monoamine oxidase B)

### 1. Parent Hit Profile
* **Candidate**: `CHEMBL116731` / PubChem **CID `633102`** (`7-Fluoro-3,4-dihydro-3-[4-(trifluoromethyl)phenyl]-1,9(2H,10H)-acridinedione`)
* **Input / PubChem SMILES**: `O=C1CC(c2ccc(C(F)(F)F)cc2)Cc2nc3ccc(F)cc3c(O)c21` (PubChem canonical keto-NH tautomer: `C1C(CC(=O)C2=C1NC3=C(C2=O)C=C(C=C3)F)C4=CC=C(C=C4)C(F)(F)F`)
* **Physicochemical Properties (PubChem)**: MW `375.3` g/mol, XLogP `3.3`, HBD `1`, HBA `7`, TPSA `46.2` Å², Rotatable Bonds `1`
* **Docking & Pocket Context**: Consensus score **`-12.748 kcal/mol`** across the bipartite MAO-B cavity defined by **substrate/FAD-proximal residues** (`FAD600_A`, `CYS172_A`, `GLN206_A`, `LEU171_A`, `PHE343_A`), the **aromatic gate** (`ILE199_A`, `TYR326_A`), and the **hydrophobic entrance cavity** (`ILE198_A`, `PHE168_A`, `TRP119_A`).

---

### 2. Matched Commercially Purchasable SAR Panel (PubChem Verified)

All 6 selected analogs were verified in PubChem (`pug_view` **Chemical Vendors** record present) to ensure direct commercial procurement.

| Role | PubChem CID | CAS | Name & Key Transformation vs. Parent (`CID 633102`) | Verified SMILES | MW / XLogP / HBD | Pocket & SAR Probe |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **Parent (Ref)** | **`633102`** | `—` | `7-F`, `N10-H`, `3-(4-CF3-Ph)` dihydroacridinedione | `C1C(CC(=O)C2=C1NC3=C(C2=O)C=C(C=C3)F)C4=CC=C(C=C4)C(F)(F)F` | 375.3 / 3.3 / 1 | Reference (`-12.748 kcal/mol`) |
| **Close Analog 1** | **`68708`** | `53966-34-0` | **Floxacrine**: `7-F → 7-Cl`, `N10-H → N10-OH` (retains `4-CF3-Ph`) | `C1C(CC(=O)C2=C1N(C3=C(C2=O)C=C(C=C3)Cl)O)C4=CC=C(C=C4)C(F)(F)F` | 407.8 / 3.5 / 1 | Probes `N10-OH` H-bond strengthening/geometry at `GLN206_A` / `CYS172_A` & `7-Cl` lipophilicity |
| **Close Analog 2** | **`613117`** | `144155-05-5` | `7-F → 7-Cl`, `4-CF3 → 4-CH3` (retains `N10-H`) | `CC1=CC=C(C=C1)C2CC3=C(C(=O)C2)C(=O)C4=C(N3)C=CC(=C4)Cl` | 337.8 / 3.3 / 1 | Isolates `4-CF3` dipole/multipole & steric volume in `TRP119_A` / `PHE168_A` / `ILE198_A` at matched XLogP (`3.3`) |
| **Close Analog 3** | **`633805`** | `—` *(not listed)* | `7-F → 7-Cl`, `4-CF3-Ph → 2,4-diCl-Ph` (retains `N10-H`) | `C1C(CC(=O)C2=C1NC3=C(C2=O)C=C(C=C3)Cl)C4=C(C=C(C=C4)Cl)Cl` | 392.7 / 5.2 / 1 | Tests ortho-substitution (`2-Cl`) twist & `4-Cl` vs `4-CF3` packing at `ILE199_A` / `TYR326_A` gate |
| **Close Analog 4** | **`613127`** | `144155-24-8` | `7-F → 6-Cl`, `4-CF3-Ph → 2,4-diCl-Ph` (regioisomer of `633805`) | `C1C(CC(=O)C2=C1NC3=C(C2=O)C=CC(=C3)Cl)C4=C(C=C(C=C4)Cl)Cl` | 392.7 / 5.2 / 1 | Matched regioisomer pair vs `633805` mapping A-ring `C7` vs `C6` vector near `FAD600_A` / `PHE343_A` |
| **Close Analog 5** | **`5744443`** | `147197-81-7` *(also `825620-25-5`)* | `7-Fluoro-2-phenyl-4-quinolone` (truncated bicyclic core, deletes cyclohexanone & `4-CF3`) | `C1=CC=C(C=C1)C2=CC(=O)C3=C(N2)C=C(C=C3)F` | 239.24 / 3.3 / 1 | Minimal pharmacophore / LE probe quantifying energetic contribution of the `1-C=O` & `4-CF3` substituent |
| **Negative Control** | **`613078`** | `144128-99-4` | `7-F → 7-Cl`, **`N10-H → N10-Et`** (retains `4-CF3-Ph` & `1,9-dione`) | `CCN1C2=C(C(=O)CC(C2)C3=CC=C(C=C3)C(F)(F)F)C(=O)C4=C1C=CC(=C4)Cl` | 419.8 / 4.3 / 0 | **Ablates `N10-H` HBD (`1 → 0`) & introduces steric clash** at `LEU171_A` / `ILE199_A` / `TYR326_A` |

---

### 3. Testable SAR & Potency-Cliff Hypothesis

1. **Primary Polar Anchor & Potency Cliff (`CID 613078` vs. Parent `CID 633102` & `CID 68708`)**:
   * **Mechanism**: The tricyclic `1,9-dioxo-tetrahydroacridine` core of `CHEMBL116731` is anchored in the MAO-B substrate cavity via an obligate H-bond network between its **`N10–H` donor / `C9=O` acceptor** (or its `9-OH/N10` tautomer) and the polar triad formed by **`GLN206_A`**, **`CYS172_A`**, and the conserved `FAD600_A`-bridging water molecule, while the `4-(trifluoromethyl)phenyl` substituent threads past the **`ILE199_A`–`TYR326_A`** gate into the hydrophobic entrance subpocket (**`PHE168_A`**, **`ILE198_A`**, **`TRP119_A`**).
   * **Predicted Cliff**: `N10`-ethylation in **`CID 613078`** (`HBD: 1 → 0`) simultaneously deletes the `N10–H` H-bond donor and projects an out-of-plane ethyl group into the narrow `LEU171_A` / `ILE199_A` / `TYR326_A` constriction. We predict a **≥30–100× loss in MAO-B inhibitory potency** (a sharp potency cliff, shifting sub-micromolar/low-micromolar inhibition to inactive `>30 µM`) relative to `CID 633102` and `CID 68708`. Conversely, **`CID 68708` (Floxacrine)** preserves `HBD = 1` via `N10–OH` and is predicted to retain or modestly modulate potency depending on `GLN206_A` / `CYS172_A` H-bond geometry.

2. **Entrance-Pocket Multipole & Steric Gating (`CID 613117` & `CID 633805`)**:
   * Comparing **`CID 613117`** (`4-CH3`, XLogP `3.3`) against the `4-CF3` series isolates the electrostatic/fluorine-C–F···π and dipolar contribution inside the `TRP119_A` / `PHE168_A` aromatic entrance pocket independent of bulk lipophilicity. A **5–15× potency drop** in `CID 613117` confirms specific `4-CF3` dipolar/fluorophilic recognition rather than nonspecific hydrophobic partitioning.
   * Comparing **`CID 633805`** (`2,4-diCl-Ph`) vs. **`CID 613127`** (`6-Cl` regioisomer) tests both ortho-dihedral twisting at the `ILE199_A` / `TYR326_A` gate and whether the A-ring halogen prefers the `C7` (`633805`) vs. `C6` (`613127`) vector adjacent to `FAD600_A` / `PHE343_A`.

3. **Minimal Scaffold Contribution (`CID 5744443`)**:
   * Removing the fused cyclohexanone (`C1=O`) and `4-CF3` tail in **`CID 5744443`** tests whether the `7-fluoro-2-phenyl-4-quinolone` core alone acts as a weak, ligand-efficient anchor (`IC50` expected **10–100× weaker** than `CID 633102`), directly quantifying the ΔΔG gained from entrance-cavity occupation.

---

### 4. Experimental Validation Plan
* **Primary Assay**: Dose-response fluorometric Amplex Red / kynuramine **human recombinant MAO-B** (and counter-screen **MAO-A** for selectivity) across all 6 purchasable compounds (8-point 3-fold dilution, `100 µM` top).
* **Confirmation Criteria**: Hypothesis is validated if (i) `CID 613078` exhibits a **≥10–30× potency cliff** (loss of activity) vs. `CID 68708`/`CID 633102`, (ii) `CID 633805` vs. `CID 613127` separates `C7` vs. `C6` A-ring vector preference, and (iii) `CID 613117` / `CID 5744443` establish clear entrance-pocket `4-CF3` and C-ring contributions.