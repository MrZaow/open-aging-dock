# Scientific Audit Dossier: cd38_CHEMBL62061 (`CHEMBL62061`)

**Target:** Human ADP-ribosyl cyclase/cyclic ADP-ribose hydrolase 1 (`CD38`, UniProt `P28907`, ChEMBL `CHEMBL4660`)  
**Candidate:** `CHEMBL62061` (`Catalog`, `ChEMBL37`)  
**SMILES:** `O=C(Nc1ccc(Cl)cc1)C1C(=O)N2c3ccccc3Cc3cccc1c32` | **InChIKey:** `KZZQXZUVFBOUBG-UHFFFAOYSA-N`  
**Verdict:** **UNCERTAIN_NEEDS_DATA**

---

## 1. Executive Summary
`CHEMBL62061` is a tricyclic pyrrolo-acridinone `4-chlorophenyl` beta-ketoamide that passes CD38 Vina docking (**`-10.723 kcal/mol`** consensus; `4XJT`: **`-10.92 kcal/mol`**, `4XJS`: **`-10.527 kcal/mol`**, `8` contacts / `1` polar, lacking catalytic `GLU146_A` and `TRP125_A`) and OpenMM MD (**`STABLE_BINDER`**, `mean RMSD = 2.46 Å`, `mean interaction = -30.38 kcal/mol`). However, it exhibits high lipophilicity (`ALogP = 4.64`, `PSA = 49.41 Å²`), carries **`2` ChEMBL structural alerts** (`Dundee:beta-keto/anhydride` and `MLSMR:Dye 11`), shows **in vivo anti-inflammatory activity (`33.0%` rat foot edema inhibition at `33 mg/kg` p.o., `PMID 2113951`)**, and belongs to a close congener series (`80.4%–84.0%` similarity, `PMID 2113951`) of potent **dual `COX` (`IC50 = 200–5700 nM`) / `5-LOX` (`IC50 = 100–2800 nM`) inhibitors**. **UNCERTAIN_NEEDS_DATA** is assigned pending CD38 enzymatic validation and `COX-1`/`COX-2`/`5-LOX`/ADMET/hERG safety profiling.

---

## 2. Physicochemical & Structural Profile
Verified from ChEMBL (`CHEMBL62061`):
- **Formula / MW:** `C22H15ClN2O2` / `374.83 Da` (`27` heavy atoms; `max_tanimoto = 0.175` vs. known CD38 actives).
- **Drug-Likeness & Polarity:** `QED = 0.6639` (`0.66` ChEMBL weighted), `ALogP = 4.64` (high lipophilicity), `PSA = 49.41 Å²`, `HBD = 1`, `HBA = 2`, `RTB = 2`, `3` aromatic rings, `0` Ro5 violations.
- **Structural Alerts (`2`):** `Dundee:beta-keto/anhydride` (enolizable 1,3-dicarbonyl carboxamide) and `MLSMR:Dye 11`. `0` mechanisms, `0` drug warnings.

---

## 3. ChEMBL, Cousin Series & Literature Evidence
- **Direct Bioactivity (`CHEMBL62061`, `1` record, Document `CHEMBL1125134`, `PMID 2113951`, *J Med Chem* 1990):** **`33.0%` inhibition of rat foot edema (RFE)** at `33 mg/kg` oral dosing (`CHEMBL376`, `CHEMBL800091`).
- **Close Cousins (`sim70_count = 4`, `3` non-self, all `PMID 2113951`):**
  - `CHEMBL62772` (`84.0%` sim): `COX IC50 = 200.0 nM`, `5-LOX IC50 = 100.0 nM` (RBL-1 cells), `9.0%` RFE at `33 mg/kg` po.
  - `CHEMBL64399` (`83.3%` sim): `COX IC50 = 2900.0 nM`, `5-LOX IC50 = 2800.0 nM`, `30.0%` RFE at `33 mg/kg` po.
  - `CHEMBL292884` (`80.4%` sim): `COX IC50 = 5700.0 nM`, `5-LOX IC50 = 800.0 nM`, `31.0%` RFE at `33 mg/kg` po.
- **Gaps:** `0` CD38 (`CHEMBL4660`), `hERG`, `CYP450`, or direct `COX`/`5-LOX` `IC50` records for `CHEMBL62061` itself; `PubChem PUG REST` returned `HTTP 503` during the audit window.

---

## 4. CD38 Pocket Engagement, Docking & MD Assessment
- **Docking (AutoDock Vina):** Consensus **`-10.723 kcal/mol`** (`4XJT`: `-10.92`; `4XJS`: `-10.527`).
- **Pocket Contacts (`8` contacts, `1` polar):** `LYS190_A`, `NA7402_A`, `SER186_A`, `SER224_A`, `THR221_A`, `TRP189_A`, `VAL185_A`, `VAL225_A` (lacks `GLU146_A` and `TRP125_A` contacts).
- **MD (OpenMM, 37 °C):** **`STABLE_BINDER`**, mean ligand RMSD **`2.46 Å`**, mean interaction energy **`-30.38 kcal/mol`**.

---

## 5. Recommended Next Experiments
1. **Human recombinant CD38 NADase `IC50` assay** (epsilon-NAD⁺ / NGD⁺ +/- `0.01%` Triton X-100).
2. **Human `COX-1`, `COX-2`, and `5-LOX` enzymatic `IC50` counter-screen** (given `100–200 nM` cousin potency and `33%` oral RFE activity, assessing NSAID-like GI/renal/CV risk).
3. **Standard ADME/Safety panel:** `hERG`, `CYP450`, kinetic solubility (`ALogP = 4.64`), and chemical stability of the beta-ketoamide.