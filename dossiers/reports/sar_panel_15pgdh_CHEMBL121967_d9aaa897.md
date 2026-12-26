<!-- task_key=sar_panel:15pgdh_CHEMBL121967 | type=sar_panel | verdict=SAR_PANEL_READY | by=@MrZaow (gemini-flash) -->

# Tier 8 SAR Panel: `15pgdh_CHEMBL121967` (15-PGDH)

## 1. Parent Compound & Structural Rationale
- **Candidate**: `CHEMBL121967` / **PubChem CID `10568740`** (`7-[(4-benzylpiperazin-1-yl)methyl]chromen-2-one`)
- **SMILES**: `O=c1ccc2ccc(CN3CCN(Cc4ccccc4)CC3)cc2o1`
- **Physicochemical Profile**: `C21H22N2O2`, MW `334.4`, XLogP `3.1`, TPSA `32.8 Å²`, HBD `0`, HBA `4`
- **Target & MD Context**: `15-PGDH` (`consensus_kcal = -10.765 kcal/mol`, `md_verdict = MARGINAL_BINDER`); pocket residues: `ALA140_A`, `GLN148_A`, `GLY184_A`, `ILE190_A`, `LEU139_A`, `LEU191_A`, `MET143_A`, `NAD302_A`, `PHE185_A`, `PRO183_A`.
- **Known Off-Target Liability**: `Ki = 2700.0 nM` (`pChEMBL = 5.57`) at human D(4) dopamine receptor (`CHEMBL219`). Note that `CID 10568740` and its C7 `7-(4-arylpiperazin-1-ylmethyl)chromen-2-one` siblings originate from a BindingDB/ChEMBL aminergic series and lack an indexed PubChem `Chemical Vendors` section, making catalog-verified regioisomeric/amide probes essential for immediate procurement alongside custom/screening follow-ups.

---

## 2. Matched Commercial SAR Panel & Negative Control

| Role | Compound Name | Verified IDs & Sourcing | Connectivity / Canonical SMILES | MW / XLogP / TPSA / HBD / HBA | Structural Delta & Pocket Hypothesis (`15-PGDH`) |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Parent** | `7-[(4-benzylpiperazin-1-yl)methyl]chromen-2-one` | `CHEMBL121967`, PubChem `CID 10568740` | `C1CN(CCN1CC2=CC=CC=C2)CC3=CC4=C(C=C3)C=CC(=O)O4` | `334.4` / `3.1` / `32.8` / `0` / `4` | Reference marginal binder (`-10.765 kcal/mol`): coumarin lactone engages `GLN148_A`; flexible benzylpiperazine spans `PRO183_A/PHE185_A/LEU191_A` near `NAD302_A`. |
| **Analog 1** *(C3-amide regioisomer)* | `3-(4-benzylpiperazine-1-carbonyl)-2H-chromen-2-one` | **CAS `324067-29-0`** *(Sigma-Aldrich / eMolecules)* | `O=c1oc2ccccc2cc1C(=O)N1CCN(Cc2ccccc2)CC1` | `C21H20N2O3` *(MW/logP not in PubChem pull)* | Shifts piperazine from C7 (`-CH2-`) to C3 (`-C(=O)-`); neutralizes N1 basicity, adds an amide HBA, and tests C3 vs C7 vector geometry toward `GLN148_A`/`NAD302_A`. |
| **Analog 2** *(Bis-amide neutralizer)* | `3-(4-Benzoylpiperazine-1-carbonyl)coumarin` | PubChem **`CID 1143426`** *(PubChem `Chemical Vendors` verified)* | `C1CN(CCN1C(=O)C2=CC=CC=C2)C(=O)C3=CC4=CC=CC=C4OC3=O` | `362.4` / `2.5` / `66.9` / `0` / `4` | Converts both N1 and N4 into neutral amides, abolishing D4 basic-amine pharmacophore and lowering entropic flexibility while testing polar HBA tolerance near `NAD302_A`. |
| **Analog 3** *(C4-linked HBD rescue)* | `4-[(4-benzylpiperazin-1-yl)methyl]-6-hydroxy-2H-chromen-2-one` | **CAS `859110-63-7`**, MDL `MFCD05675110` *(ChemSrc / 10xChem)* | *(C4-CH2-benzylpiperazine on 6-OH coumarin; `C21H22N2O3`)* | `350.41` / `—` / `—` / `1` / `—` | Retains intact `4-benzylpiperazin-1-ylmethyl` tail at C4 and adds a `6-OH` H-bond donor (`HBD = 1`) to test productive H-bonding with `GLN148_A` / polar rim. |
| **Analog 4** *(Minimal amide linker)* | `2-Oxo-N-(phenylmethyl)-2H-1-benzopyran-3-carboxamide` | PubChem **`CID 120587`**, **CAS `1846-90-8`** *(PubChem `Chemical Vendors` verified)* | `C1=CC=C(C=C1)CNC(=O)C2=CC3=CC=CC=C3OC2=O` | `279.29` / `3.4` / `55.4` / `1` / `3` | Removes piperazine core while preserving coumarin + terminal benzyl via secondary amide (`HBD = 1`); probes whether piperazine is essential for `PRO183_A/GLY184_A/MET143_A` packing. |
| **Analog 5** *(Polar carboxamide probe)* | `1-[(7,8-Dimethyl-2-oxochromen-4-yl)methyl]piperidine-4-carboxamide` | PubChem **`CID 2603986`** *(PubChem `Chemical Vendors` verified)* | `CC1=C(C2=C(C=C1)C(=CC(=O)O2)CN3CCC(CC3)C(=O)N)C` | `314.4` / `1.4` / `72.6` / `1` / `4` | Replaces benzyl tail with primary carboxamide (`HBD = 1`, `ΔXLogP = -1.7`) + 7,8-diMe coumarin; tests if polar H-bonding at the distal pocket outperforms hydrophobic `PHE185_A/ILE190_A` fill. |
| **Neg. Control** *(Lactone-ablated isostere)* | `1-Benzyl-4-chroman-2-ylmethyl-piperazine` | PubChem **`CID 10758200`**, `CHEMBL179648` *(PubChem/BindingDB; no PubChem vendor)* | `C1CC2=CC=CC=C2OC1CN3CCN(CC3)CC4=CC=CC=C4` | `322.4` / `3.7` / `15.7` / `0` / `3` | **Primary mechanistic negative control**: reduces/removes the C2 lactone `=O` (`TPSA 32.8 → 15.7 Å²`, `HBA 4 → 3`) and pyrone planarity, directly ablating `GLN148_A` H-bonding while keeping the benzylpiperazine intact. |

> **Commercial Steric/Truncated Backup Controls (Verified Purchasable)**:
> - **Truncated Coumarin Control**: `4-(benzylamino)-2H-chromen-2-one` (PubChem **`CID 825502`**, `Chemical Vendors` verified; SMILES `C1=CC=C(C=C1)CNC2=CC(=O)OC3=CC=CC=C32`, MW `251.28`, XLogP `3.1`, TPSA `38.3`, HBD `1`, HBA `3`) — isosteric `XLogP = 3.1` control lacking the piperazine spacer.
> - **Polysubstituted Steric-Clash Control**: `4-((4-Benzylpiperazin-1-yl)methyl)-6-chloro-5,7-dimethyl-2H-chromen-2-one dihydrochloride` (**CAS `1177994-49-8`**, CymitQuimica) — tests steric congestion around the coumarin core within `ALA140_A / LEU139_A / MET143_A`.
>
> **C7-Exact Congeneric Follow-ups (ChEMBL/BindingDB Siblings for Custom Synthesis / Resupply)**:
> `CID 9883552` (`CHEMBL122140`, des-CH2 Ph, MW `320.4`), `CID 9840797` (`CHEMBL121884`, 4-F-Ph, MW `338.4`), `CID 9884771` (`CHEMBL124050`, 4-OMe-Ph, MW `350.4`), `CID 9928553` (`CHEMBL125763`, 4-Cl-Ph, MW `354.8`), and steric-clash `CID 9929581` (`CHEMBL123663`, 4-tBu-Ph, MW `376.5`, XLogP `5.0`).

---

## 3. Testable SAR & Potency-Cliff Hypothesis

1. **Why `CHEMBL121967` Is a Marginal Binder (`MD = MARGINAL_BINDER`)**:
   - In 15-PGDH, `GLN148_A` (alongside the catalytic triad vicinity) acts as a critical polar anchoring residue, whereas `LEU139_A`, `ALA140_A`, `MET143_A`, `PRO183_A`, `GLY184_A`, `PHE185_A`, `ILE190_A`, and `LEU191_A` form the adjacent hydrophobic substrate channel beside `NAD302_A`.
   - `CHEMBL121967` has **`HBD = 0`** and a flexible 2-methylene-bridged tertiary dibasic piperazine (`7-CH2-N1...N4-CH2-Ph`). In MD, the single coumarin lactone carbonyl (`C=O`) provides only a weak monodentate anchor to `GLN148_A` while the protonatable benzylpiperazine pays a desolvation and conformational entropy penalty inside the lipophilic `PHE185_A/LEU191_A` channel, explaining why docking (`-10.765 kcal/mol`) overestimates stability relative to MD.

2. **Falsifiable Potency-Cliff Predictions (15-PGDH Biochemical IC50 / Thermal Shift)**:
   - **Lactone Cliff (`CID 10758200` vs Parent)**: Removing the coumarin C2 `=O` and pyrone aromaticity (`TPSA 32.8 → 15.7 Å²`) will cause a **≥10-fold loss of inhibition** (or complete loss of ΔTm stabilization) if `GLN148_A` lactone H-bonding is the primary anchoring contact.
   - **HBD Rescue & Basic-Amine Test (`CAS 859110-63-7` & `CID 1143426` vs `CAS 324067-29-0`)**:
     - If `6-OH` (`CAS 859110-63-7`, `HBD = 1`) gains **≥3–5× potency**, adding an explicit H-bond donor toward `GLN148_A`/polar rim is the primary path out of the marginal-binder regime.
     - Comparing `CAS 324067-29-0` (basic N4 retained, amide N1) vs `CID 1143426` (both N1/N4 neutral amides) isolates whether a protonated N4 amine is required for `15-PGDH` binding or merely drives `CHEMBL219` (D4) off-target affinity (`2.7 µM`). Retention of 15-PGDH activity in `CID 1143426` provides an immediate selectivity cliff away from D4.
   - **Piperazine Spacer vs Hydrophobic Tail Requirement (`CID 120587` & `CID 2603986`)**:
     - Loss of activity in `CID 120587` (piperazine deleted) confirms the piperazine ring provides essential space-filling contacts against `PRO183_A/GLY184_A/MET143_A`.
     - Loss of activity in polar `CID 2603986` (`XLogP = 1.4`) coupled with retention in `CAS 324067-29-0` confirms the distal `PHE185_A/ILE190_A/LEU191_A` subpocket requires an aromatic/lipophilic ring rather than a polar carboxamide.