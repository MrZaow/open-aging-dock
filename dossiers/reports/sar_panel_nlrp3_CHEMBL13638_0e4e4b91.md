<!-- task_key=sar_panel:nlrp3_CHEMBL13638 | type=sar_panel | verdict=SAR_PANEL_READY | by=@MrZaow (gemini-flash) -->

# Tier 8 SAR Follow-Up Panel: `CHEMBL13638` (`nlrp3_CHEMBL13638`)

## 1. Parent Compound & Binding Context
- **Candidate**: `CHEMBL13638` (PubChem CID `11036845`), `1-(3-Cyanophenyl)-3-[3-[(3-cyanophenyl)carbamoylamino]cyclohexyl]urea`
- **SMILES**: `N#Cc1cccc(NC(=O)NC2CCCC(NC(=O)Nc3cccc(C#N)c3)C2)c1`
- **Physicochemical Profile**: MW `402.4` Da | XLogP `2.4` | TPSA `130` Å² | HBD `4` | HBA `4`
- **Target & Pocket**: NLRP3 NACHT (`consensus_kcal = -9.356`, MD verdict `STABLE_BINDER`); key interacting residues span the Walker A P-loop (`ALA227_A`, `ALA228_A`, `GLY229_A`), hydrophobic/aromatic subpocket (`PRO352_A`, `ILE411_A`, `LEU413_A`, `PHE575_A`), and polar triad (`ARG578_A`, `GLU629_A`, `ASP662_A`).
- **Baseline Evidence**: Novel/unannotated against NLRP3 (`0` ChEMBL nM activity records, `0` PubMed hits, `0` clinical trials; parent CID `11036845` lacks direct catalog vendor listings in PubChem).

---

## 2. Commercially Purchasable Matched SAR Panel (5 Close Analogs + 1 Negative Control)

All six compounds are verified in PubChem with active `Chemical Vendors` listings (`vendors=True`).

| Role | Compound Name | PubChem CID | CAS / Catalog ID | SMILES | Structural Change vs. Parent | SAR Axis Probed |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **Parent** *(ref)* | `1-(3-Cyanophenyl)-3-[3-[(3-cyanophenyl)carbamoylamino]cyclohexyl]urea` | `11036845` | `CHEMBL13638` *(no vendor)* | `N#Cc1cccc(NC(=O)NC2CCCC(NC(=O)Nc3cccc(C#N)c3)C2)c1` | Reference | Bivalent bis-urea anchor |
| **Analog 1** *(Truncation)* | `1-(3-Cyanophenyl)-3-cyclohexylurea` | `972800` | CAS `708991-13-3` (`ZINC613172`) | `N#Cc1cccc(NC(=O)NC2CCCCC2)c1` | Deletes 1 `3-CN-phenylurea` arm (MW `243.30`, XLogP `2.6`, TPSA `64.9`, HBD `2`) | Monovalent half-pharmacophore sufficiency |
| **Analog 2** *(Regioisomer)* | `1-(4-Cyanophenyl)-3-cyclohexylurea` | `972813` | CAS `501004-01-9` (`CHEMBL3661383`) | `N#Cc1ccc(NC(=O)NC2CCCCC2)cc1` | Half-arm + `3-CN` → `4-CN` shift (MW `243.30`, XLogP `2.6`, TPSA `64.9`, HBD `2`) | Nitrile HBA vector to `ARG578_A` / `GLY229_A` |
| **Analog 3** *(Bioisostere)* | `1-(3-Chlorophenyl)-3-cyclohexylurea` | `751320` | CAS `72802-45-0` (`CHEMBL192293`) | `O=C(Nc1cccc(Cl)c1)NC1CCCCC1` | Half-arm + `3-CN` → `3-Cl` (MW `252.74`, XLogP `3.5`, TPSA `41.1`, HBA `1`) | Polar HBA (`-CN`) vs. lipophilic EWG (`-Cl`) |
| **Analog 4** *(Steric/EWG)* | `1-Cyclohexyl-3-[3-(trifluoromethyl)phenyl]urea` | `294966` | CAS `197455-73-5` | `FC(F)(F)c1cccc(NC(=O)NC2CCCCC2)c1` | Half-arm + `3-CN` → `3-CF3` (MW `286.29`, XLogP `4.2`, TPSA `41.1`, HBA `4`) | Inductive EWG & meta-pocket steric tolerance (`ILE411_A`/`PHE575_A`) |
| **Analog 5** *(Bis-urea Span)* | `1,1'-(Cyclohexane-1,4-diyl)bis(3-(3-chlorophenyl)urea)` | `2344757` | `Z56262067` / `AKOS034449541` | `O=C(Nc1cccc(Cl)c1)NC1CCC(NC(=O)Nc2cccc(Cl)c2)CC1` | Retains bis-urea; `1,3-` → `1,4-` cyclohexyl + `3-CN` → `3-Cl` | Bivalent bridge geometry & `1,3` vs `1,4` exit vector |
| **Negative Control** | `1-(3-Cyanophenyl)-3-cyclohexyl-1-methylurea` | `61624111` | `AKOS010888241` | `CN(C(=O)NC1CCCCC1)c1cccc(C#N)c1` | `N`-methylation of anilide urea NH on `CID 972800` | Bidentate urea HBD ablation + `cis`-urea steric clash |

---

## 3. Testable SAR & Potency-Cliff Hypotheses

1. **Bivalent Bridging vs. Single-Arm Anchoring (`CHEMBL13638` vs. `CID 972800` & `CID 2344757`)**:
   - *Hypothesis*: `CHEMBL13638` achieves its `-9.356 kcal/mol` stability by using one `3-cyanophenylurea` arm to engage the Walker A / polar site (`ALA227_A`–`GLY229_A`, `ARG578_A`, `GLU629_A`) while the `1,3`-cyclohexylene core projects the second arm toward `ASP662_A` and `PHE575_A`.
   - *Testable Prediction*: If bivalent bridging drives affinity, `CID 972800` (single arm) will show a ≥5–10-fold potency drop (`ΔIC50`) relative to resynthesized `CHEMBL13638`, whereas `CID 2344757` (linear `1,4`-bis-urea) will test whether the acute `1,3`-bend is strictly required or if a `1,4`-span still bridges `GLU629_A`–`ASP662_A`.
2. **Nitrile Vector & H-Bond Acceptor Cliff (`CID 972800` vs. `CID 972813`, `CID 751320`, `CID 294966`)**:
   - *Hypothesis*: The `meta`-nitrile (`3-CN`) aligns with `ARG578_A` / P-loop `GLY229_A` NH while placing the aryl ring onto `PHE575_A`. Shifting to `4-CN` (`CID 972813`) or removing the linear HBA (`3-Cl` `CID 751320`, `3-CF3` `CID 294966`) tests whether directional H-bonding or lipophilic/inductive packing dominates.
   - *Testable Prediction*: A sharp potency loss in `CID 972813` (`4-CN`) and `CID 751320` (`3-Cl`) relative to `CID 972800` (`3-CN`) confirms a strict directional `3-CN` H-bond; conversely, retained or improved activity in `CID 751320` / `CID 294966` indicates hydrophobic subpocket complementarity (`ILE411_A`, `LEU413_A`, `PRO352_A`, `PHE575_A`) dominates and opens optimization toward lower-TPSA (`41.1` Å²) `3-Cl`/`3-CF3` bis-ureas (`CID 2344757`).
3. **Matched Negative-Control Cliff (`CID 972800` vs. `CID 61624111`)**:
   - *Mechanism*: `N`-methylation of the anilide nitrogen in `CID 61624111` preserves the `3-CN`, carbonyl, and cyclohexyl moieties, yet causes a **two-factor potency cliff**: (a) removes one urea `-NH-` donor required for bidentate H-bonding to `GLU629_A`/`ASP662_A`, and (b) biases the urea toward a twisted `cis`-amide rotamer that sterically clashes with `ILE411_A`/`LEU413_A`/`PHE575_A`.
   - *Expected Assay Readout*: `CID 61624111` should be inactive (`>30–100 µM` or baseline) in NLRP3 ATPase / IL-1β cellular and biophysical (SPR/DSF) validation assays, ruling out nonspecific lipophilic aggregation from the `3-cyanophenyl-cyclohexylurea` scaffold.