<!-- task_key=sar_panel:15pgdh_CHEMBL25730 | type=sar_panel | verdict=SAR_PANEL_READY | by=@MrZaow (gemini-flash) -->

## Tier 8 SAR Panel: `15pgdh_CHEMBL25730`

### 1. Parent Anchor & Pocket Context
- **Candidate:** `CHEMBL25730` | **PubChem CID:** `10021240` | **IUPAC:** `4-(benzylamino)-N-(3,4-dimethyl-1,2-oxazol-5-yl)benzenesulfonamide`
- **SMILES:** `CC1=C(ON=C1C)NS(=O)(=O)C2=CC=C(C=C2)NCC3=CC=CC=C3`
- **Physicochemical Profile:** MW `357.4`, XLogP `3.2`, HBD `2`, HBA `6`, TPSA `92.6 Å²`, Rotatable Bonds `6`
- **Docking & MD Context:** Consensus `-9.782 kcal/mol` (`STABLE_BINDER`) in 15-PGDH (`NAD(+)`-dependent) engaging polar/cofactor residues (`GLN148_A`, `GLY184_A`, `NAD302_A`) and the hydrophobic substrate channel (`LEU139_A`, `ALA140_A`, `MET143_A`, `ILE190_A`, `LEU191_A`, `ILE194_A`, `MET213_A`).
- **Known Bioactivity / Selectivity Flag:** Weak Endothelin-1 receptor activity in ChEMBL (`CHEMBL4566` / `CHEMBL252`, `IC50 = 9800.0 nM`, `pChEMBL = 5.01`; `CHEMBL374` `Kb = 100000.0 nM`).

---

### 2. Matched Commercially Purchasable SAR Panel (5 Analogs + 1 Negative Control)

All analogs are verified in PubChem with active `Chemical Vendors` listings (`HasVendors=True`).

| Role | ID (CID / ChEMBL) | CAS | Delta vs. Parent (`CHEMBL25730`) | MW / XLogP | HBD / HBA / TPSA | Verified SMILES | Mechanistic Probe |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **Parent** | CID `10021240` / `CHEMBL25730` | — | Reference (`-NH-CH2-Ph`) | 357.4 / 3.2 | 2 / 6 / 92.6 | `CC1=C(ON=C1C)NS(=O)(=O)C2=CC=C(C=C2)NCC3=CC=CC=C3` | Dual polar head + flexible benzyl hydrophobic tail |
| **Analog 1** | CID `987764` | `292052-07-4` | `-NH-CH2-` → `-NH-C(=O)-` (benzamide) | 371.4 / 2.5 | 2 / 6 / 110 | `CC1=C(ON=C1C)NS(=O)(=O)C2=CC=C(C=C2)NC(=O)C3=CC=CC=C3` | Tests linker rigidification (sp² amide), reduced aniline basicity, and carbonyl HBA tolerance near `MET143_A`/`ILE190_A` |
| **Analog 2** | CID `1182484` / `CHEMBL1587969` | `292052-11-0` | `-NH-C(=O)-Ph` → `-NH-C(=O)-(2-Me-Ph)` | 385.4 / 2.9 | 2 / 6 / 110 | `CC1=CC=CC=C1C(=O)NC2=CC=C(C=C2)S(=O)(=O)NC3=C(C(=NO3)C)C` | Ortho-methyl twists the distal aryl ring out of plane; probes lateral steric wall (`ILE190_A`/`LEU191_A`/`MET213_A`) |
| **Analog 3** | CID `15453170` / `CHEMBL311258` | `166963-33-3` | `-NH-CH2-` deleted → direct `4-biphenyl` | 328.4 / 3.3 | 1 / 5 / 80.6 | `CC1=C(ON=C1C)NS(=O)(=O)C2=CC=C(C=C2)C3=CC=CC=C3` | Removes aniline HBD & shortens axis ~2.5 Å; isolates whether aniline NH is dispensable for binding |
| **Analog 4** | CID `659894` / `CHEMBL1440923` | `303792-43-0` | `-NH-CH2-` → `-NH-C(=O)-CH2-O-` (phenoxyacetamide) | 401.4 / 2.6 | 2 / 7 / 119 | `CC1=C(ON=C1C)NS(=O)(=O)C2=CC=C(C=C2)NC(=O)COC3=CC=CC=C3` | Extends linker (+2 heavy atoms) to map distal channel depth toward `ILE194_A`/`MET213_A` |
| **Analog 5** | CID `10470588` / `CHEMBL286682` | — | `-NH-CH2-Ph` → `-NH-CH2CH2CH3` | 309.39 / 2.6 | 2 / 6 / 92.6 | `CCCNC1=CC=C(C=C1)S(=O)(=O)NC2=C(C(=NO2)C)C` | Preserves secondary aniline NH & propyl chain while deleting distal phenyl ring; quantifies terminal π/vdW gain |
| **Negative Control** | CID `6662` (Acetylsulfisoxazole) | `80-74-0` | Sulfonamide `NH` acetylated (`-N(Ac)SO2-`) + `-NH2` tail | 309.34 / 1.3 | 1 / 6 / 115 | `CC1=C(ON=C1C)N(C(=O)C)S(=O)(=O)C2=CC=C(C=C2)N` | Caps acidic sulfonamide NH & introduces acetyl clash at `GLN148_A`/`GLY184_A`/`NAD302_A` while removing benzyl tail |

*(Optional core benchmark: `Sulfisoxazole`, PubChem CID `5344` / `CHEMBL453`, `HasVendors=True`, MW `267.31`, XLogP `1`, SMILES `CC1=C(ON=C1C)NS(=O)(=O)C2=CC=C(C=C2)N` retains the free sulfonamide NH without the benzyl group, cleanly separating tail truncation from sulfonamide-NH capping when paired with `CID 6662`.)*

---

### 3. Testable SAR Hypothesis & Potency-Cliff Predictions

1. **Primary Polar Anchor Cliff (Sulfonamide NH at `GLN148_A` / `GLY184_A` / `NAD302_A`):**
   - **Hypothesis:** `CHEMBL25730` anchors into the catalytic/cofactor pocket via its acidic N-(3,4-dimethylisoxazol-5-yl)sulfonamide (`NH`/`SO2` + isoxazole `N/O`) engaging `GLN148_A`, `GLY184_A`, and `NAD302_A`.
   - **Prediction:** Capping this sulfonamide NH and removing the hydrophobic tail in **CID `6662` (Acetylsulfisoxazole)** will abolish the key polar contact and create an orthogonal steric clash at `GLN148_A`/`NAD302_A`, producing a **>10–100-fold potency cliff** (loss of inhibition / ΔTm collapse relative to `CHEMBL25730`).
2. **Hydrophobic Channel Packing & Linker Geometry (`LEU139_A`–`MET213_A`):**
   - **Distal Phenyl Contribution (`CID 10470588` vs. `CHEMBL25730`):** Deleting the terminal phenyl ring (`-NH-nPr`) reduces hydrophobic surface complementarity with `ILE190_A`/`LEU191_A`/`ILE194_A`/`MET213_A`; a **5–20-fold drop in potency** confirms that the distal aromatic ring drives affinity beyond the core sulfisoxazole warhead.
   - **Aniline HBD & Length Tolerance (`CID 15453170`, `CID 987764`, `CID 659894`):** If **CID `15453170`** (biphenyl, no aniline NH, shorter axis) retains activity within 2–3-fold while **CID `987764`** (planar benzamide) or **CID `659894`** (extended phenoxyacetamide) lose activity, the secondary aniline NH is dispensable and the channel favors a compact, apolar biaryl vector; conversely, if **CID `987764`** improves or matches parent while **CID `1182484`** (ortho-tolyl twist) drops >5-fold, the pocket enforces strict planarity near `MET143_A`/`ILE190_A`.
3. **Experimental Validation Plan:**
   - Profile all 7 compounds (parent + 5 analogs + negative control `CID 6662`) in a 10-point dose–response **15-PGDH NAD(+)-coupled enzymatic fluorescence/absorbance assay** (PGD2 or 15-keto-PGE2 substrate) alongside orthogonal **DSF/thermal shift (ΔTm)** in the presence of excess `NAD+`, plus counter-screen active hits against Endothelin-1 receptor (`CHEMBL4566`) to confirm selectivity separation.