<!-- task_key=sar_panel:15pgdh_CHEMBL15001 | type=sar_panel | verdict=SAR_PANEL_READY | by=@MrZaow (gemini-flash) -->

## Tier 8 SAR Panel — `15pgdh_CHEMBL15001` (`CHEMBL15001` / PubChem CID `54681225`)

**Target:** 15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (`15-PGDH`)  
**Parent Hit:** `4-hydroxy-3-[(3-methylphenyl)methylsulfanyl]-6-phenylpyran-2-one` (`CHEMBL15001`, CID `54681225`, `Cc1cccc(CSc2c(O)cc(-c3ccccc3)oc2=O)c1`, MW `324.4`, XLogP `4.4`, HBD `1`, HBA `4`, TPSA `71.8 Å²`)  
**MD / Docking Anchor:** Consensus `-10.479 kcal/mol` (`STABLE_BINDER`); pocket contacts: `LEU139_A`, `ALA140_A`, `MET143_A`, `GLN148_A`, `GLY184_A`, `PHE185_A`, `ILE190_A`, `LEU191_A`, `ILE194_A`, and cofactor `NAD302_A`. Known ChEMBL bioactivity is limited to weak HIV-1 protease inhibition (`CHEMBL243`, `IC50 = 8540.0 nM`, `pChEMBL = 5.07`), with zero clinical trials or prior 15-PGDH PubMed records.

---

### Matched Purchasable SAR Analog Panel + Matched Negative Control

| Role | PubChem CID | CAS | Name | SMILES | MW / XLogP | Verified Vendors (PubChem) | SAR Vector Probed |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **Parent** | `54681225` | — | `4-hydroxy-3-[(3-methylphenyl)methylsulfanyl]-6-phenylpyran-2-one` | `CC1=CC(=CC=C1)CSC2=C(C=C(OC2=O)C3=CC=CC=C3)O` | `324.4` / `4.4` | `ABI Chem` | Reference hit (`-10.479 kcal/mol`) |
| **Analog 1** | `54690937` | — | `3-benzyl-4-hydroxy-6-phenylpyran-2-one` | `C1=CC=C(C=C1)CC2=C(C=C(OC2=O)C3=CC=CC=C3)O` | `278.3` / `3.7` | `ABI Chem`, `Aurora Fine Chemicals LLC` | Linker & *m*-Me deletion (`-SCH2-` → `-CH2-`); tests S-atom/meta-methyl packing in `LEU191_A`/`ILE194_A` |
| **Analog 2** | `135447422` | `14895-21-7` | `3-benzoyl-4-hydroxy-6-phenylpyran-2-one` | `C1=CC=C(C=C1)C2=CC(=C(C(=O)O2)C(=O)C3=CC=CC=C3)O` | `292.3` / `3.9` | `ChemBridge`, `Molport`, `Mcule`, `ZINC`, `Aurora Fine Chemicals LLC`, `ABI Chem` | Rigid carbonyl linker (`-SCH2-` → `-C(=O)-`); induces intramolecular H-bond with C4-OH and planarizes C3 aryl |
| **Analog 3** | `135435553` | `65384-67-0` | `4-hydroxy-3-(4-methylbenzoyl)-6-(4-methylphenyl)pyran-2-one` | `CC1=CC=C(C=C1)C2=CC(=C(C(=O)O2)C(=O)C3=CC=C(C=C3)C)O` | `320.3` / `4.6` | `ChemBridge`, `Molport`, `Vitas-M Laboratory`, `Mcule`, `ZINC`, `ABI Chem` | Matched pair to `135447422`; restores MW/lipophilicity (`320.3`/`4.6`) via bis-*p*-methylation along `LEU139_A`/`PHE185_A`/`ILE190_A` |
| **Analog 4** | `54684644` | — | `4-hydroxy-3-phenylsulfanylchromen-2-one` | `C1=CC=C(C=C1)SC2=C(C3=CC=CC=C3OC2=O)O` | `270.3` / `3.6` | `ChemBridge`, `Molport`, `Specs`, `ZINC`, `Aurora Fine Chemicals LLC`, `ABI Chem` | Core fusion (6-Ph-pyrone → 4-OH-coumarin) retaining C3-`S`-Ph; tests coplanar fused ring vs twisted 6-Ph in `ALA140_A`/`MET143_A` |
| **Analog 5** | `54686112` | `15074-18-7` | `3-benzyl-4-hydroxychromen-2-one` | `C1=CC=C(C=C1)CC2=C(C3=CC=CC=C3OC2=O)O` | `252.26` / `2.7` | `ChemBridge`, `ASINEX`, `Molport`, `Mcule`, `Angene Chemical`, `ABI Chem` | Core fusion + C3-benzyl (`-CH2-`); isolates C3-linker effect (`S` vs `CH2`) on the 4-hydroxycoumarin scaffold |
| **Neg. Control** | `2784892` | `110229-42-0` | `3-benzyl-4-chlorochromen-2-one` | `C1=CC=C(C=C1)CC2=C(C3=CC=CC=C3OC2=O)Cl` | `270.71` / `4.2` | `Molport`, `Mcule`, `ZINC`, `Aurora Fine Chemicals LLC`, `ABI Chem` | **Matched negative control to Analog 5 (`54686112`)**: C4-OH → C4-Cl (`HBD: 1→0`, `TPSA: 46.5→26.3 Å²`) ablates `GLN148_A`/`NAD302_A` polar contact |

---

### Testable SAR & Potency-Cliff Hypothesis

1. **Primary Polar Anchor & Enolic Activity Cliff (`CID 54686112` vs. Negative Control `CID 2784892`):**  
   In `15-PGDH`, the acidic C4-OH (`HBD = 1`) and adjacent C2=O lactone of `CHEMBL15001` anchor against `GLN148_A` and the `GLY184_A`/`NAD302_A` cofactor-proximal polar subpocket. Replacing C4-OH with C4-Cl in the matched pair `CID 2784892` (`HBD = 0`, `TPSA = 26.3 Å²`) preserves the exact steric footprint of `CID 54686112` (`3-benzyl-4-hydroxychromen-2-one`) while eliminating the H-bond donor and negative-charge delocalization at C4, predicting a **≥10–50× potency cliff** (complete loss of sub-micromolar 15-PGDH inhibition).

2. **Intramolecular H-Bond Modulation (`CID 54690937` vs. `CID 135447422`):**  
   In `CID 135447422` (and `CID 135435553`), replacing the flexible `-SCH2-` / `-CH2-` spacer with a 3-benzoyl `-C(=O)-` group locks C4-OH into a six-membered intramolecular chelate H-bond with the exocyclic ketone oxygen. Comparing `CID 54690937` (free C4-OH donor, flexible benzyl) against `CID 135447422` (chelated C4-OH, rigid benzoyl) directly tests whether `GLN148_A` / `NAD302_A` requires an unchelated C4-OH/enolate and out-of-plane benzyl orientation to reach the `-10.479 kcal/mol` pose.

3. **Hydrophobic Subpocket Geometry (`CID 54681225` → `54690937` → `54684644` / `54686112`):**  
   Stepping from parent `CID 54681225` to `CID 54690937` (`-SCH2-` → `-CH2-`, loss of *m*-Me) measures the energetic contribution of the thioether dihedral and 3-methyl hydrophobic contact with `LEU191_A`/`ILE194_A`/`PHE185_A`. Stepping further to fused coumarins `CID 54684644` and `CID 54686112` tests whether forcing the C6-phenyl substituent into a coplanar benzopyrone ring disrupts shape complementarity across `LEU139_A`, `ALA140_A`, and `MET143_A`.