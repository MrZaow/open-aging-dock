<!-- task_key=sar_panel:nlrp3_BROAD_00556 | type=sar_panel | verdict=SAR_PANEL_READY | by=@MrZaow (gemini-flash) -->

## Tier 8 SAR Panel — AZD9668 (Alvelestat) vs. NLRP3 NACHT Pocket

**Target:** NACHT, LRR and PYD domains-containing protein 3 (`nlrp3`)  
**Parent Hit:** **AZD9668 (Alvelestat)** — PubChem CID `46861623` | CAS `848141-11-7` (HCl salt CID `179458164`, CAS `1240425-11-9`) | Consensus Score `-10.072 kcal/mol` (`STABLE_BINDER`, Phase 2; NCT01034982, NCT00769119, NCT02597101, NCT00949975, NCT01147549)  
**Binding Site Residues:** `ALA227_A, ALA228_A, ARG351_A, ARG578_A, ILE411_A, ILE574_A, LEU413_A, MET661_A, PHE410_A, PRO352_A`  
**Parent SMILES:** `CC1=C(C=C(C(=O)N1C2=CC=CC(=C2)C(F)(F)F)C(=O)NCC3=NC=C(C=C3)S(=O)(=O)C)C4=CC=NN4C` (`MW 545.5`, `XLogP 2.5`, `HBD 1`, `HBA 9`, `TPSA 123`, `RotB 6`)

---

### 1. Matched SAR Analog & Negative-Control Panel

| Role | Name / Alias | PubChem CID | CAS | Sourcing / Commercial Vendors (Verified) | Key Structural Delta vs. AZD9668 | MW / XLogP / HBD / HBA | Verified SMILES |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **Parent** | **AZD9668 (Alvelestat)** | `46861623` | `848141-11-7` | MedChemExpress, Selleck, TargetMol, BLD Pharm, MolPort, AKos | Reference `6-methyl-2-pyridone-3-carboxamide` | `545.5` / `2.5` / `1` / `9` | `CC1=C(C=C(C(=O)N1C2=CC=CC(=C2)C(F)(F)F)C(=O)NCC3=NC=C(C=C3)S(=O)(=O)C)C4=CC=NN4C` |
| **Close Analog 1** | C6-des-methyl AZD9668 (`CCG-269920` / `HMS3653K19`) | `75731913` | *Not listed in PubChem* | ZINC, ICCB-Longwood Screening Facility (Harvard) | Deletes C6-Me (`-CH3 -> -H`) on 2-pyridone core | `531.5` / `2.1` / `1` / `9` | `CN1C(=CC=N1)C2=CN(C(=O)C(=C2)C(=O)NCC3=NC=C(C=C3)S(=O)(=O)C)C4=CC=CC(=C4)C(F)(F)F` |
| **Close Analog 2** | C5-iodo AZD9668 analog | `171326187` | *Not listed in PubChem* | MolPort, Mcule | Replaces C5 `1-methyl-1H-pyrazol-5-yl` with `-I` | `591.3` / `3.1` / `1` / `8` | `CC1=C(C=C(C(=O)N1C2=CC=CC(=C2)C(F)(F)F)C(=O)NCC3=NC=C(C=C3)S(=O)(=O)C)I` |
| **Close Analog 3** | **AZD-9819** | `24890141` | `956907-23-6` | MedChemExpress, TargetMol, BLD Pharm, MolPort | Pyrazinone core hop; tail truncated to `N-Et`; `4-CN-Ph` pyrazole | `492.5` / `4.3` / `1` / `8` | `CCNC(=O)C1=NC(=C(N(C1=O)C2=CC=CC(=C2)C(F)(F)F)C)C3=CC=NN3C4=CC=C(C=C4)C#N` |
| **Close Analog 4** | `CHEMBL3617962` | `11619625` | `694475-15-5` | ZINC; specialist catalog (`crochem.com`) | Deletes C5 pyrazole (`-> -H`); pyridine-2-yl `N -> CH` (phenyl sulfone) | `464.5` / `4.0` / `1` / `7` | `CC1=CC=C(C(=O)N1C2=CC=CC(=C2)C(F)(F)F)C(=O)NCC3=CC=C(C=C3)S(=O)(=O)C` |
| **Close Analog 5** | `CHEMBL3617966` | `17755151` | `957116-14-2` | Specialist catalog (`chemsrc.com`) / BindingDB | Retains 2-pyridone core; truncates tail to `N-Me`; `4-CN-Ph` pyrazole | `477.4` / `4.1` / `1` / `7` | `CC1=C(C=C(C(=O)N1C2=CC=CC(=C2)C(F)(F)F)C(=O)NC)C3=CC=NN3C4=CC=C(C=C4)C#N` |
| **Negative Control** | `N`-ethyl tertiary amide analog (des-6-Me) | `89077600` | *Not listed in PubChem* | Patent/library analog (tosylate salt CID `89077599`) | Caps amide H-bond donor (`-CONH- -> -CON(Et)-`); `HBD 1 -> 0` + steric clash; C6-Me -> H | `559.6` / `2.1` / `0` / `9` | `CCN(CC1=NC=C(C=C1)S(=O)(=O)C)C(=O)C2=CC(=CN(C2=O)C3=CC=CC(=C3)C(F)(F)F)C4=CC=NN4C` |

*(Optional secondary tail-deletion probe if a polar-tail-less fragment is desired for custom plate follow-up: C3-carboxylic acid precursor **CID `59455875`**, SMILES `CC1=C(C=C(C(=O)N1C2=CC=CC(=C2)C(F)(F)F)C(=O)O)C3=CC=NN3C`, `MW 377.3`, `XLogP 3.0`, `HBD 1`, `HBA 7`.)*

---

### 2. Testable SAR & Potency-Cliff Hypothesis in the NLRP3 NACHT Pocket

AZD9668 (`-10.072 kcal/mol`) occupies the NLRP3 NACHT allosteric cleft bounded by the Walker A backbone (`ALA227_A`, `ALA228_A`), polar gatekeepers (`ARG351_A`, `ARG578_A`, `PRO352_A`), and a deep hydrophobic shelf (`PHE410_A`, `ILE411_A`, `LEU413_A`, `ILE574_A`, `MET661_A`). This panel decomposes four independent energetic drivers and predicts three sharp potency cliffs:

1. **H-Bond Donor & Coplanar Amide Cliff (`CID 89077600` Negative Control):**  
   In AZD9668, the C3 secondary carboxamide (`-C(=O)NH-`) forms an intramolecular H-bond lock with the C2 pyridone carbonyl (`C2=O`) and/or presents its `NH` donor toward the `ALA227_A`/`ALA228_A`–`PRO352_A` polar bridge. Replacing `-NH-` with `-N(Et)-` in **CID `89077600`** (`HBD: 1 -> 0`) abolishes the sole H-bond donor, breaks amide-pyridone coplanarity, and introduces an ethyl steric clash at the `ARG351_A`/`PRO352_A` constriction. **Prediction:** >=10–30-fold loss of NLRP3 inhibition (ATPase / IL-1beta release) relative to AZD9668 (and relative to the matched secondary amide **CID `75731913`**), establishing that target engagement is polar-anchor-driven rather than non-specific hydrophobicity (`XLogP 2.1` vs. `2.5`).

2. **Conformational Pre-Organization Cliff (`CID 75731913` vs. `CID 46861623`):**  
   The C6-methyl group on AZD9668 enforces near-orthogonal torsion angles on both the `N1-(3-CF3-phenyl)` ring (packing into `PHE410_A`/`ILE411_A`/`LEU413_A`/`ILE574_A`/`MET661_A`) and the `C5-(1-methylpyrazol-5-yl)` ring. Deleting C6-Me in **CID `75731913`** lowers the rotational barrier (`XLogP 2.1`), increasing entropic penalty upon binding. **Prediction:** Moderate 3–10-fold potency drop if orthogonal twist is required to avoid `ILE411_A`/`PRO352_A` clashes; flat SAR if the pocket induces the twist without penalty.

3. **Sulfonyl-Pyridine Tail vs. C5-Pyrazole Decomposition (`CID 24890141`, `CID 17755151`, `CID 11619625`, `CID 171326187`):**  
   - **Tail necessity (`CID 24890141` [AZD-9819] & `CID 17755151`):** Truncating the `5-(methylsulfonyl)pyridin-2-ylmethyl` tail to `N-ethyl` (`24890141`) or `N-methyl` (`17755151`) removes the terminal `-SO2Me` and pyridyl-N acceptors directed toward `ARG351_A`/`ARG578_A` while substituting `4-cyanophenyl` onto the pyrazole (`XLogP 4.1–4.3`). If `ARG351_A`/`ARG578_A` require the sulfone oxygens for stabilization, **both `24890141` and `17755151` will show a >=10-fold potency cliff**, whereas comparing `24890141` (pyrazinone) vs. `17755151` (2-pyridone) isolates the C4-N core-hop effect (`~2–3 kcal/mol` desolvation/dipole shift).  
   - **C5-pyrazole vector (`CID 171326187` & `CID 11619625`):** Swapping the C5 `1-methylpyrazol-5-yl` for `-I` (**CID `171326187`**) preserves the entire sulfonyl-pyridine tail and C6-methyl twist while testing whether C5 makes an essential polar contact (e.g., pyrazole N2 to `ARG578_A`) or merely fills hydrophobic volume (`LEU413_A`/`ILE574_A`). **CID `11619625`** additionally deletes the pyridyl-N (`-> phenyl`), testing whether the pyridyl-N participates in a bidentate `ARG351_A` interaction alongside the sulfone.

---

### 3. Recommended Assay Cascade
1. **Primary Orthogonal Readout:** Dose-response inhibition of Nigericin- or ATP-induced IL-1beta release in LPS-primed THP-1 / human PBMC macrophages (plus CellTiter-Glo cytotoxicity counter-screen), testing all 6 analogs alongside AZD9668 (`46861623`) and MCC950 positive control.  
2. **Direct Target Engagement:** NLRP3 NACHT ATPase activity or nanoDSF / SPR thermal-shift against recombinant human NLRP3 NACHT-LRR, using **CID `89077600`** to confirm specific loss of binding upon `HBD` ablation and **CID `171326187`** + **CID `11619625`** to map the `ARG351_A`/`ARG578_A` electrostatic requirement.