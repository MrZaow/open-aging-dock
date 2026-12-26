<!-- task_key=sar_panel:15pgdh_CHEMBL113750 | type=sar_panel | verdict=SAR_PANEL_READY | by=@MrZaow (gemini-flash) -->

# Tier 8 SAR Panel — `CHEMBL113750` (PubChem CID `10640029`) vs. 15-PGDH

## 1. Parent Profile & Binding-Site Context
- **Parent:** `CHEMBL113750` / **CID `10640029`** — `5-[3-(4-Benzyl-piperidin-1-yl)-prop-1-ynyl]-1H-indole` (`C1CN(CCC1CC2=CC=CC=C2)CC#CC3=CC4=C(C=C3)NC=C4`, MW `328.4`, XLogP `5`, HBD `1`, HBA `1`).
- **15-PGDH Docking / MD:** Consensus `-10.968 kcal/mol`, `STABLE_BINDER`; pocket residues: `ASN95_A`, `GLN148_A`, `GLY184_A`, `PHE185_A`, `LEU139_A`, `ALA140_A`, `ILE190_A`, `LEU191_A`, `ILE194_A`, and cofactor `NAD302_A`.
- **Known Bioactivity & Off-Target Note:** Only 3 ChEMBL records exist (`CHEMBL2015`, NMDA GluN1, PMID `10978188`: `IC50 = 15,000 nM` at NR1A/2B; `>100,000 nM` at NR1A/2A and NR1A/2C), with 0 PubMed PK/safety/novelty papers and 0 clinical trials. Because the core scaffold derives from an NR2B antagonist series (`PMID 10978188`), **15-PGDH enzymatic IC50** and **NR2B counter-screening** should be run in parallel.

---

## 2. Matched Commercial SAR Panel (5 Close Analogs + 1 Negative Control)

| Role | PubChem CID (CAS) | Name & Canonical SMILES | MW / XLogP / HBD | Structural Delta vs. Parent | Verified Vendors (PubChem / Catalog) |
| :--- | :--- | :--- | :---: | :--- | :--- |
| **Parent** | `10640029` *(no CAS; `CHEMBL113750`)* | `5-[3-(4-Benzyl-piperidin-1-yl)-prop-1-ynyl]-1H-indole`<br>`C1CN(CCC1CC2=CC=CC=C2)CC#CC3=CC4=C(C=C3)NC=C4` | 328.4 / 5 / 1 | Reference (`5-indole` + `propargyl` + `4-benzylpiperidine`) | Literature / ChEMBL reference |
| **Analog 1** *(Core bioisostere)* | `9863010` (**CAS `302799-86-6`**; `CHEMBL117260`, **TCS 46b**) | `5-(3-(4-Benzylpiperidin-1-yl)prop-1-ynyl)-1,3-dihydrobenzimidazol-2-one`<br>`C1CN(CCC1CC2=CC=CC=C2)CC#CC3=CC4=C(C=C3)NC(=O)N4` | 345.4 / 3.5 / 2 | `5-indole` → `5-benzimidazol-2-one`; preserves exact `propargyl-4-benzylpiperidine` & basic amine | Tocris Bioscience, Sigma-Aldrich, Santa Cruz Biotechnology, Molport, AKos |
| **Analog 2** *(Linker / basicity)* | `9861817` (**CAS `251106-46-4`**) | `(4-benzylpiperidin-1-yl)(1H-indol-5-yl)methanone`<br>`C1CN(CCC1CC2=CC=CC=C2)C(=O)C3=CC4=C(C=C3)NC=C4` | 318.4 / 4.2 / 1 | `-C#C-CH2-N<` → `-C(=O)-N<` amide; removes basic amine & shortens spacer | Molport, Vitas-M Laboratory, AKos, Mcule |
| **Analog 3** *(3C saturated linker)* | `4806872` (**CAS `260427-81-4`**) | `1-(4-Benzylpiperidin-1-yl)-3-(1H-indol-3-yl)propan-1-one`<br>`C1CN(CCC1CC2=CC=CC=C2)C(=O)CCC3=CNC4=CC=CC=C43` | 346.5 / 4.4 / 1 | `5-indole-C#C-CH2-` → `3-indole-CH2-CH2-C(=O)-`; keeps 3C spacer length, removes alkyne rigidity & basic N | Molport, ChemBridge, Vitas-M Laboratory, AKos, Mcule |
| **Analog 4** *(NH vector shift)* | `9204502` (**CAS `919735-30-1`**) | `(4-benzylpiperidin-1-yl)(1H-indol-2-yl)methanone`<br>`C1CN(CCC1CC2=CC=CC=C2)C(=O)C3=CC4=CC=CC=C4N3` | 318.4 / 4.9 / 1 | `5-indole` → `2-indole` amide; repositions indole NH donor adjacent to carbonyl | Molport, ABI Chem, Vitas-M Laboratory, AKos |
| **Analog 5** *(Basic amine + 1C)* | `23935301` *(no CAS listed)* | `3-[(4-benzyl-1-piperidinyl)methyl]-1H-indole`<br>`C1CN(CCC1CC2=CC=CC=C2)CC3=CNC4=CC=CC=C43` | 304.4 / 4.5 / 1 | `-C#C-CH2-` → `-CH2-` at indole C3; retains protonatable piperidine tertiary amine | ChemBridge, Molport, Mcule |
| **Negative Control** *(HBD knockout MMP)* | `6461236` (**CAS `260428-27-1`**) | `1-(1-Benzofuran-2-carbonyl)-4-benzylpiperidine`<br>`C1CN(CCC1CC2=CC=CC=C2)C(=O)C3=CC4=CC=CC=C4O3` | 319.4 / 5 / **0** | Single-atom **NH → O** swap vs. Analog 4 (`CID 9204502`), ablating the indole NH H-bond donor (`HBD = 0`) | ChemBridge, Molport, AKos, ABI Chem, Vitas-M Laboratory, Mcule |

*(Secondary propargyl-core negative-control option if needed for direct `sp`-alkyne matching: **CID `26396571`**, `Ethyl 4-benzyl-1-(3-phenyl-2-propyn-1-yl)-4-piperidinecarboxylate`, `HBD = 0`, stocked by Molport/ChemBridge/Mcule/Ambinter, which deletes the indole NH and introduces a bulky C4-`CO2Et` steric clash in the hydrophobic subpocket.)*

---

## 3. Testable SAR & Potency-Cliff Hypotheses

1. **Polar Anchor & NAD302 / GLN148 / ASN95 H-Bond Hypothesis (Cliff Driver #1 — `CID 6461236` vs. `CID 9204502` & `CID 9863010`):**
   - `CHEMBL113750` places its hydrophobic `4-benzylpiperidine` tail inside the aliphatic/aromatic cleft (`LEU139_A`, `ALA140_A`, `PHE185_A`, `ILE190_A`, `LEU191_A`, `ILE194_A`) while projecting the linear `5-ethynyl-1H-indole` toward the polar cofactor-proximal region (`GLN148_A`, `ASN95_A`, `GLY184_A`, `NAD302_A`).
   - **Prediction:** Removing the sole H-bond donor via the single-atom `NH → O` substitution in **`CID 6461236`** (`HBD = 0`) will cause a **≥10–30× potency cliff** (or complete loss of inhibition up to `30–50 µM`) relative to its exact matched pair **`CID 9204502`** (`HBD = 1`). Conversely, **`CID 9863010`** (TCS 46b, `HBD = 2`) should either retain/improve potency by forming a bidentate H-bond network with `GLN148_A`/`ASN95_A` and `NAD302_A`, or reveal a selectivity divergence against NR2B (since TCS 46b is a potent NR2B antagonist).

2. **Alkyne Geometry & Tertiary Amine Basicity Hypothesis (Cliff Driver #2 — `CID 9861817`, `CID 4806872`, `CID 23935301`):**
   - **Prediction A (Spacer & Rigidity):** If the rigid `~3.8 Å` linear propargyl vector is essential to span from `NAD302_A`/`GLN148_A` to the `LEU139–ILE194` subpocket without entropic penalty, compressing the linker to the 1-carbon amide **`CID 9861817`** or `1C` amine **`CID 23935301`** will produce a sharp **potency drop**, whereas the 3-carbon flexible propanamide **`CID 4806872`** will partially rescue activity if distance (rather than `sp` linearity or piperidine basicity) dominates.
   - **Prediction B (Piperidine Basicity):** If protonated piperidine `N+` engages `NAD302_A` pyrophosphate/ribose or `GLY184_A` backbone carbonyls, **`CID 23935301`** (basic amine) will outperform non-basic amides (`CID 9861817`, `CID 4806872`, `CID 9204502`) at matched molecular weight, cleanly deconvoluting basicity vs. geometry across this 6-compound purchase list.