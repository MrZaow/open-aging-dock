<!-- task_key=sar_panel:nlrp3_BROAD_04290 | type=sar_panel | verdict=SAR_PANEL_READY | by=@MrZaow (gemini-flash) -->

## Tier 8 SAR Panel — Tecovirimat (`BROAD_04290`) on NLRP3 NACHT

### 1. Candidate & Binding-Pocket Context
- **Parent Hit:** **Tecovirimat** (`ST-246`, `TPOXX`; ChEMBL `CHEMBL1257073`, PubChem CID `16124688`, CAS `869572-92-9`, Phase: `Launched`).
- **Docking & Novelty Context:** Consensus score `-9.43 kcal/mol` (`md_verdict: null`) in the NLRP3 NACHT allosteric cleft (`ALA227_A`, `ALA228_A`, `PRO352_A`, `PHE410_A`, `ILE411_A`, `THR439_A`, `ARG578_A`, `LEU628_A`, `MET661_A`, `ASP662_A`), which overlaps the canonical MCC950/CRID3 Walker A–adjacent pocket where `ARG578_A` and `ALA227_A`/`ALA228_A` anchor polar warheads. `pubmed_novelty` returned `[]`, indicating no prior direct NLRP3 binding validation, while clinical PK/safety is established (`NCT04971109`, `NCT02474589`, `NCT04392739`).
- **Pharmacophore Anatomy:** (1) Rigid hydrophobic tricyclo[3.2.2.0²˒⁴]non-8-ene cage packing against `PRO352_A`, `PHE410_A`, `ILE411_A`, `LEU628_A`, `MET661_A`, and `ALA227_A`/`ALA228_A`; (2) central acyl-hydrazide / cyclic imide (`HBD = 1`, `HBA = 3`, `TPSA = 66.48 Å²`) engaging `ARG578_A`, `THR439_A`, and/or `ASP662_A`; (3) `4-(trifluoromethyl)benzoyl` headgroup probing the `PHE410_A`/`ILE411_A` subpocket.

---

### 2. Matched Commercial SAR Panel (5 Close Analogs + 1 Negative Control)

All analogs are commercially purchasable via **MolPort** (mapped via EBI UniChem + ChEMBL; *Note: CAS numbers are unavailable for the MolPort screening analogs, so exact verified PubChem CIDs, ChEMBL IDs, and MolPort stock IDs are provided*).

| Role | Compound / Modification | ChEMBL ID | PubChem CID | MolPort ID (CAS) | MW / ALogP / HBD-HBA / TPSA | Canonical SMILES | SAR Perturbation & Pocket Rationale |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **Parent** | **Tecovirimat** (`4-CF₃`, intact tetracyclic cage) | `CHEMBL1257073` | `16124688` | CAS `869572-92-9` | 376.33 / 2.40 / 1–3 / 66.48 | `O=C(NN1C(=O)[C@@H]2[C@@H]3C=C[C@@H]([C@H]4C[C@@H]34)[C@@H]2C1=O)c1ccc(C(F)(F)F)cc1` | Reference binder (`-9.43 kcal/mol`); strong EWG `4-CF₃` lowers hydrazide `NH` pKa for `ASP662_A`/`THR439_A` H-bonding and fills `PHE410_A`/`ILE411_A`. |
| **Analog 1** | **4-Chloro** (`4-CF₃ → 4-Cl`) | `CHEMBL1543236` | `2884507` | `Molport-001-930-391` | 342.78 / 2.04 / 1–3 / 66.48 | `O=C(NN1C(=O)C2C3C=CC(C4CC34)C2C1=O)c1ccc(Cl)cc1` | Tests whether `4-CF₃` fluorophilic dipolar interactions are needed vs simpler hydrophobic `4-Cl` substitution (72.7% Tanimoto sim.). |
| **Analog 2** | **4-Bromo** (`4-CF₃ → 4-Br`) | `CHEMBL1707970` | `2864596` | `Molport-001-938-474` | 387.23 / 2.15 / 1–3 / 66.48 | `O=C(NN1C(=O)C2C3C=CC(C4CC34)C2C1=O)c1ccc(Br)cc1` | Near-isosteric vdW volume to `CF₃` with σ-hole halogen-bond potential toward `THR439_A`/`ASP662_A` (74.4% sim.). |
| **Analog 3** | **4-Methyl** (`4-CF₃ → 4-CH₃`) | `CHEMBL1894234` | `2832410` | `Molport-001-837-537` | 322.36 / 1.69 / 1–3 / 66.48 | `Cc1ccc(C(=O)NN2C(=O)C3C4C=CC(C5CC45)C3C2=O)cc1` | Electron-donating para-Me weakens hydrazide `NH` acidity while preserving para-sterics; isolates electronic contribution to polar anchoring (72.7% sim.). |
| **Analog 4** | **3-Chloro** (`4-Cl → 3-Cl` regioisomer) | `CHEMBL1328415` | `2883900` | `Molport-002-182-537` | 342.78 / 2.04 / 1–3 / 66.48 | `O=C(NN1C(=O)C2C3C=CC(C4CC34)C2C1=O)c1cccc(Cl)c1` | Matched meta-regioisomer to Analog 1 (`CHEMBL1543236`); maps exit-vector tolerance in the `PHE410_A`–`ILE411_A`–`LEU628_A` cleft (60.0% sim.). |
| **Analog 5** | **Norbornene 4-Methyl** (cyclopropane deletion) | `CHEMBL1710274` | `16411069` | `Molport-002-557-987` | 296.33 / 1.45 / 1–3 / 66.48 | `Cc1ccc(C(=O)NN2C(=O)C3C4C=CC(C4)[C@@H]3C2=O)cc1` | Matched core-truncated pair to Analog 3 (`CHEMBL1894234`); deletes the fused cyclopropane ring to test cage packing against `PRO352_A`/`MET661_A`/`ALA227_A`–`ALA228_A` (51.0% sim.). |
| **Neg. Control** | **2-Chloro** (`ortho`-Cl twist & HBD block) | `CHEMBL1505431` | `12005186` | `Molport-007-561-796` | 342.78 / 2.04 / 1–3 / 66.48 | `O=C(NN1C(=O)C2C3C=CC(C4CC34)C2C1=O)c1ccccc1Cl` | Exact constitutional isomer of Analogs 1 & 4; *ortho*-Cl forces out-of-plane aryl torsion and intramolecularly shields/sterically blocks the hydrazide `NH` polar contact with `ARG578_A`/`THR439_A` while clashing at `PHE410_A` (56.0% sim.). |

*(Note: Avoid using the ring-opened analog `NIOCH-14`, `CHEMBL5269665` / CID `57330419` / CAS `1268015-38-8`, as a negative control because it can thermally cyclize back to tecovirimat in aqueous/assay media.)*

---

### 3. Testable SAR & Potency-Cliff Hypothesis

1. **Primary Potency Cliff (Hydrazide Planarity & Polar Contact Gate — `CHEMBL1505431` vs `CHEMBL1543236`/`CHEMBL1328415`):**
   - **Hypothesis:** Productive NLRP3 NACHT engagement requires a **coplanar benzoyl-hydrazide conformation** so the central `NH` donor and flanking imide/amide carbonyls form a bidentate polar network across `ARG578_A`, `THR439_A`, and/or `ASP662_A` adjacent to the Walker A `ALA227_A`–`ALA228_A` loop. Shifting the chlorine from *para* (`CHEMBL1543236`) or *meta* (`CHEMBL1328415`) to *ortho* (`CHEMBL1505431`, identical MW `342.78` and ALogP `2.04`) introduces an *ortho*-Cl steric twist and `N–H···Cl` intramolecular shielding that disrupts coplanarity and creates a steric clash with `PHE410_A`/`ILE411_A`, predicting a **≥10-fold potency cliff** (loss of NLRP3 ATPase/IL-1β inhibition and loss of DSF $\Delta T_m$ stabilization).
2. **Electronic vs Fluorophilic Subpocket Test (`CHEMBL1257073` vs `CHEMBL1543236`, `CHEMBL1707970`, `CHEMBL1894234`):**
   - **Hypothesis:** If `4-CF₃` acts primarily by acidifying the hydrazide `NH` to strengthen the `ASP662_A`/`THR439_A` H-bond, potency will rank **`4-CF₃ > 4-Cl ≈ 4-Br > 4-CH₃`**. Conversely, if the `PHE410_A`/`ILE411_A` pocket is volume-driven, `4-Br` (`MW 387.23`) will match tecovirimat while `4-CH₃` will drop modestly.
3. **Hydrophobic Cage Complementarity (`CHEMBL1894234` vs `CHEMBL1710274`):**
   - **Hypothesis:** Deleting the cyclopropane bridge (`CHEMBL1710274`, MW `296.33`) reduces van der Waals contact area against the `PRO352_A`/`LEU628_A`/`MET661_A` floor; a **≥3–5× IC₅₀ loss** relative to `CHEMBL1894234` confirms that the rigid tricyclic cage—not merely the hydrazide warhead—drives the `-9.43 kcal/mol` consensus affinity.

### 4. Recommended Assay Cascade
1. **Biophysical Target Engagement:** NanoDSF / thermal shift on recombinant human NLRP3 NACHT (with and without ATP/ADP; compare WT vs `R578A` or `A228V` point mutants if available) across all 7 compounds (`tecovirimat` + 6 analogs).
2. **Biochemical & Cellular Activity:** NLRP3 ATPase inhibition + LPS/nigericin-stimulated IL-1β release in THP-1 or human PBMCs (10-point dose–response, `0.01–30 µM`) with parallel CellTiter-Glo cytotoxicity counter-screen.