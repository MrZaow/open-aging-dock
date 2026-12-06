# Scientific Audit Dossier: cd38_CHEMBL59756 (`CHEMBL59756`)

**Target:** Human ADP-ribosyl cyclase/cyclic ADP-ribose hydrolase 1 (`CD38`, UniProt `P28907`, ChEMBL `CHEMBL4660`)  
**Candidate:** `CHEMBL59756` (`Catalog`, `ChEMBL37`)  
**SMILES:** `O=C(Nc1nc(-c2ccccc2)ns1)C1C(=O)N2CCCc3cc(F)cc1c32` | **InChIKey:** `WFLAEKBUUZZTRA-UHFFFAOYSA-N`  
**Verdict:** **UNCERTAIN_NEEDS_DATA**

---

## 1. Executive Summary
`CHEMBL59756` is a fluorinated tricyclic pyrrolo-quinolinone `1,2,4-thiadiazol-5-yl` carboxamide that passes CD38 ensemble docking and MD benchmarks: Vina consensus **`-10.852 kcal/mol`** (`4XJT`: **`-11.242 kcal/mol`**, `4XJS`: **`-10.462 kcal/mol`**, beating the `-10.48 kcal/mol` cutoff by `0.372 kcal/mol`), **`9` pocket contacts (`6` polar)**, and **`STABLE_BINDER`** MD (`mean RMSD = 1.764 Å`, `mean interaction = -29.55 kcal/mol`). It is Ro5-compliant (`QED = 0.6915`, `ALogP = 3.36`, `PSA = 75.19 Å²`), but carries **`2` structural alerts** (`Dundee:beta-keto/anhydride` and `MLSMR:Dye 11`), has **`0` ChEMBL analogs at `>=70%` similarity**, **`0` CD38 experimental data**, and shows micromolar **dual `COX` (`IC50 = 5000.0 nM`) / `5-LOX` (`IC50 = 17000.0 nM`) inhibition** in 1990 RBL-1 cell assays (`PMID 2113951`). **UNCERTAIN_NEEDS_DATA** is assigned pending CD38 enzymatic validation, COX-1/COX-2/5-LOX GI/renal risk profiling, and ADMET/hERG data.

---

## 2. Physicochemical & Structural Profile
Verified from ChEMBL (`CHEMBL59756`):
- **Formula / MW:** `C20H15FN4O2S` / `394.43 Da` (`28` heavy atoms; `max_tanimoto = 0.1684` vs. known CD38 actives).
- **Drug-Likeness & Polarity:** `QED = 0.6915` (`0.69` ChEMBL weighted), `ALogP = 3.36`, `PSA = 75.19 Å²`, `HBD = 1`, `HBA = 5`, `RTB = 3`, `3` aromatic rings, **`0` Ro5 violations**.
- **Structural Alerts (`2`):** `Dundee:beta-keto/anhydride` (1,3-dicarbonyl / beta-ketoamide enolizable motif) and `MLSMR:Dye 11` (heterocyclic dye-like substructure). `0` mechanisms, `0` drug warnings.

---

## 3. ChEMBL & Literature Evidence
- **ChEMBL (`CHEMBL59756`, `2` records, Document `CHEMBL1125134`, `PMID 2113951`, *J Med Chem* 1990):** Dual anti-inflammatory inhibitor in rat basophilic leukemia (`RBL-1`) cells:
  - **Cyclooxygenase (`CHEMBL2095157`):** `IC50 = 5000.0 nM` (`pChEMBL = 5.30`, `CHEMBL760771`).
  - **5-Lipoxygenase (`CHEMBL312`):** `IC50 = 17000.0 nM` (`pChEMBL = 4.77`, `CHEMBL619928`).
- **Novelty & Gaps:** `sim70_count = 1` (self only, `0` cousins). `0` PubMed hits for `CHEMBL59756` alone; `PubChem PUG REST` returned `HTTP 503` during the audit window. **`0` CD38 (`CHEMBL4660`)**, `hERG`, `CYP450`, or human safety records.

---

## 4. CD38 Pocket Engagement, Docking & MD Assessment
- **Docking (AutoDock Vina):** Consensus **`-10.852 kcal/mol`** (`4XJT`: `-11.242 kcal/mol`; `4XJS`: `-10.462 kcal/mol`).
- **Pocket Contacts (`9` contacts, `6` polar):** `GLU146_A`, `LYS190_A`, `NA7402_A` (kept cofactor), `SER186_A`, `SER220_A`, `SER224_A`, `THR221_A`, `TRP125_A`, `TRP189_A`, `VAL187_A` — forming an extensive `6`-contact polar network across the catalytic floor.
- **MD (OpenMM, 37 °C):** **`STABLE_BINDER`**, mean ligand RMSD **`1.764 Å`**, mean interaction energy **`-29.55 kcal/mol`**.

---

## 5. Recommended Next Experiments
1. **Human recombinant CD38 NADase `IC50` assay** (epsilon-NAD⁺ / NGD⁺ readout +/- `0.01%` Triton X-100 to rule out colloidal/enol aggregation).
2. **Human recombinant `COX-1`, `COX-2`, and `5-LOX` selectivity panel** to assess whether chronic `COX` inhibition poses geriatric GI/renal toxicity.
3. **Standard ADME/Safety panel:** `hERG`, `CYP3A4/2D6/2C9`, kinetic solubility, and chemical/tautomeric stability of the beta-ketoamide core.