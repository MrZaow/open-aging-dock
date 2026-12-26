<!-- task_key=sar_panel:nlrp3_CHEMBL1163524 | type=sar_panel | verdict=SAR_PANEL_READY | by=@MrZaow (gemini-flash) -->

## Tier 8 SAR Panel — `CHEMBL1163524` (`nlrp3_CHEMBL1163524`)

### 1. Parent Anchor & Pocket Context
- **Parent:** `CHEMBL1163524` | PubChem **CID 46906281** (`3-[4-(4-fluorobenzoyl)piperidine-1-carbonyl]benzenesulfonamide`)
- **SMILES:** `NS(=O)(=O)c1cccc(C(=O)N2CCC(C(=O)c3ccc(F)cc3)CC2)c1`
- **Properties:** `C19H19FN2O4S`, MW `390.4`, XLogP `1.9`, TPSA `106 Å²`, HBD `1`, HBA `6`
- **Docking / MD:** Consensus `-9.251 kcal/mol`, MD verdict `STABLE_BINDER`
- **Prior Evidence:** Pre-fetched PubMed (`0`), ClinicalTrials (`0`), and ChEMBL (`CHEMBL1165992`: liver microsomes CL `13.0 mL/min/g`, 11β-HSD1 `IC50 = 30,000 nM`) show no prior NLRP3 annotation, establishing novelty.
- **NACHT Pocket Contacts:** `ALA227_A`, `ALA228_A`, `ARG578_A`, `ASP662_A`, `GLN624_A`, `GLU629_A`, `ILE411_A`, `LEU413_A`, `LEU628_A`, `MET661_A`. Structurally, the *meta*-primary sulfonamide (`-SO2NH2`) acts as the polar warhead engaging the Walker A (`ALA227_A`/`ALA228_A`) and HD2/NBD polar network (`ARG578_A`, `GLN624_A`, `GLU629_A`, `ASP662_A`), while the `4-(4-fluorobenzoyl)piperidine` tail occupies the adjacent hydrophobic subpocket (`ILE411_A`, `LEU413_A`, `LEU628_A`, `MET661_A`).

---

### 2. Matched Commercial SAR Panel (5 Close Analogs + 1 Negative Control)

| # | PubChem CID | CAS / ChEMBL | Role | Structural Delta vs. `CHEMBL1163524` | MW / XLogP / TPSA / HBD | Verified PubChem Vendors | Connectivity SMILES |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **P** | **46906281** | `—` / `CHEMBL1163524` | **Parent** | *meta*-`SO2NH2`; 4-F benzoyl tail | 390.4 / 1.9 / 106 / 1 | `Catalog` (ChEMBL / BindingDB / MolGenie) | `C1CN(CCC1C(=O)C2=CC=C(C=C2)F)C(=O)C3=CC(=CC=C3)S(=O)(=O)N` |
| **1** | **71935993** | `—` / `—` | **Close Analog** (core/tail probe) | Retains *meta*-`SO2NH2`; 2,4-diMe on benzamide ring; `4-F → H` on tail | 400.5 / 2.5 / 106 / 1 | Enamine, Ambinter, AKos, ZINC | `CC1=CC(=C(C=C1C(=O)N2CCC(CC2)C(=O)C3=CC=CC=C3)S(=O)(=O)N)C` |
| **2** | **31827988** | `—` / `—` | **Close Analog** (conformational + tail steric) | Retains *meta*-`SO2NH2`; *ortho*-Br on benzamide; `4-F → 2,4-diMe` on tail | 479.4 / 3.2 / 106 / 1 | Enamine, Ambinter, AKos, Aurora, ZINC | `CC1=CC(=C(C=C1)C(=O)C2CCN(CC2)C(=O)C3=C(C=CC(=C3)S(=O)(=O)N)Br)C` |
| **3** | **78875225** | `—` / `—` | **Close Analog** (hydrophobic tail extension) | Retains *meta*-`SO2NH2`; 2-Me *ortho* to sulfonamide; `4-F → 4-iBu` on tail | 442.6 / 3.7 / 106 / 1 | AKos, Aurora | `CC1=C(C=C(C=C1)C(=O)N2CCC(CC2)C(=O)C3=CC=C(C=C3)CC(C)C)S(=O)(=O)N` |
| **4** | **55845230** | `—` / `—` | **Close Analog** (vector + *N*-Me probe) | *meta* → *para* `-SO2NHMe`; `4-F → 2,5-diF` on benzoyl tail | 422.4 / 2.4 / 91.9 / 1 | AKos, Ambinter | `CNS(=O)(=O)C1=CC=C(C=C1)C(=O)N2CCC(CC2)C(=O)C3=C(C=CC(=C3)F)F` |
| **5** | **55909153** | `—` / `—` | **Close Analog** (*N*-Et donor steric probe) | *meta*-`SO2NHEt` + `4-F` on sulfamoyl ring; `4-F → H` on tail | 418.5 / 2.7 / 91.9 / 1 | AKos, Aurora | `CCNS(=O)(=O)C1=CC(=C(C=C1)F)C(=O)N2CCC(CC2)C(=O)C3=CC=CC=C3` |
| **NC** | **1437062** | `599205-21-7` / `CHEMBL1163764` | **Negative Control** (matched pair) | **Deletes *meta*-`SO2NH2` (`-SO2NH2 → -H`)**; preserves exact `4-F` benzoylpiperidine | 311.3 / 3.3 / 37.4 / 0 | ASINEX, AKos, ZINC | `C1CN(CCC1C(=O)C2=CC=C(C=C2)F)C(=O)C3=CC=CC=C3` |

*Note:* Exact non-catalog pairs `CID 46906380` (`CHEMBL1164371`, *para*-`SO2NH2`) and `CID 34680044` (des-F *meta*-`SO2NH2`) exist in PubChem without listed commercial vendors; **1–5** + **NC** above were selected specifically because all six have verified commercial supplier listings. An optional tertiary-sulfonamide follow-up (**CID 26080185**, `-SO2NMe2`, HBD `0`, AKos) can further isolate `-SO2-` acceptor vs. `-NH2` donor contributions.

---

### 3. Testable SAR Hypothesis & Predicted Potency Cliff

1. **Primary Polar Anchor Drives Binding (Predicted ≥100-fold Potency Cliff in `NC`):**
   - In the NLRP3 NACHT cavity, `CHEMBL1163524` relies on its *meta*-primary sulfonamide (`-SO2NH2`) to satisfy a dual donor/acceptor H-bond network with Walker A (`ALA227_A`/`ALA228_A`) and the polar `ARG578_A`/`GLN624_A`/`GLU629_A`/`ASP662_A` cluster (analogous to the sulfonylurea/sulfonamide anchor in known NACHT inhibitors).
   - **Prediction (`CID 1437062` / `NC`):** Deleting `-SO2NH2` (`TPSA` drops from `106` to `37.4 Å²`, `HBD` `1 → 0`) while keeping the rest of the scaffold identical will trigger a **complete potency cliff (>100× loss in binding/IC50)** in NLRP3 ATPase/NanoBRET or IL-1β release assays.

2. **Sulfonamide Geometry & *N*-Substitution Tolerance (`4`, `5` vs. `1`):**
   - **Prediction:** **Analog 1 (`CID 71935993`)**, which retains the unhindered primary *meta*-`SO2NH2`, should retain measurable affinity (within 2–5× of parent if the 2,4-dimethylamide twist is tolerated). By contrast, shifting to *para*-`SO2NHMe` (**Analog 4, `CID 55845230`**) or *N*-ethylating the sulfonamide (**Analog 5, `CID 55909153`**) alters exit vector geometry and introduces steric clash near `GLU629_A`/`ASP662_A`, predicting a **5–30× potency drop** relative to unhindered `-SO2NH2`.

3. **Hydrophobic Subpocket Volume & Benzamide Dihedral (`2`, `3`):**
   - **Prediction:** **Analog 2 (`CID 31827988`)** (*ortho*-Br locking a perpendicular benzamide twist) and **Analog 3 (`CID 78875225`)** (bulky *para*-isobutyl tail) probe steric limits around `ILE411_A`, `LEU413_A`, `LEU628_A`, and `MET661_A`. Tolerance of `3` supports hydrophobic subpocket expansion; sharp loss on `2` or `3` maps a hard steric wall at the distal aryl site.

4. **Falsification Criterion:** If `NC` (`CID 1437062`) retains activity comparable to `CHEMBL1163524` (`<3×` shift), then binding is driven non-specifically by the `4-(4-fluorobenzoyl)piperidine` core rather than the predicted NACHT polar sulfonamide clamp.