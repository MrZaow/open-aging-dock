# Scientific Audit Dossier: cd38_CHEMBL46362 (`CHEMBL46362`)

**Target:** Human ADP-ribosyl cyclase/cyclic ADP-ribose hydrolase 1 (`CD38`, UniProt `P28907`, ChEMBL `CHEMBL4660`)  
**Candidate:** `CHEMBL46362` (`Catalog`, `ChEMBL37`)  
**SMILES:** `O=C(O)c1cc(=O)c2ccc(OCc3ccc4ccccc4n3)cc2o1` | **InChIKey:** `OEWOGUZQPCEFMV-UHFFFAOYSA-N`  
**Verdict:** **UNCERTAIN_NEEDS_DATA**

---

## 1. Executive Summary
`CHEMBL46362` is a `6-(quinolin-2-ylmethoxy)chromone-2-carboxylic acid` that passes CD38 ensemble docking (`-10.683 kcal/mol` consensus; `4XJT`: **`-11.324 kcal/mol`**, `4XJS`: **`-10.043 kcal/mol`**, **`9` contacts / `5` polar**) and OpenMM MD validation (**`STABLE_BINDER`**, `mean RMSD = 1.80 Å`, `mean interaction = -20.38 kcal/mol`). It is alert-free (**`0` ChEMBL alerts**, **`0` Ro5 violations**, `QED = 0.6063`, `ALogP = 3.62`, `PSA = 89.63 Å²`). In ChEMBL, it shows weak **cysteinyl leukotriene receptor 1 (`CYSLTR1` / LTD4) affinity (`Ki = 7000.0 nM`, `PMID 1851845`)**, while a `72.7%` structural cousin (`CHEMBL4531256`, `CHEMBL4418491`) inhibits **human `LOXL2` (`IC50 < 300.0 nM`)**. Because it has **`0` CD38 experimental data** and **`0` hERG/ADME records**, **UNCERTAIN_NEEDS_DATA** is assigned pending CD38 enzymatic validation and `LOXL2`/`CYSLTR1` counter-screening.

---

## 2. Physicochemical & Structural Profile
Verified from ChEMBL (`CHEMBL46362`):
- **Formula / MW:** `C20H13NO5` / `347.33 Da` (`26` heavy atoms; `max_tanimoto = 0.1688` vs. known CD38 actives).
- **Drug-Likeness & Polarity:** `QED = 0.6063` (`0.61` ChEMBL weighted), `ALogP = 3.62`, `PSA = 89.63 Å²` (carboxylate + chromone-4-one), `HBD = 1`, `HBA = 5`, `RTB = 4`, `4` aromatic rings, **`0` Ro5 violations**.
- **Structural Alerts (`0`):** Clean across ChEMBL alert sets; `0` mechanism records, `0` drug warnings.

---

## 3. ChEMBL, Cousin Series & Literature Evidence
- **ChEMBL (`CHEMBL46362`, `1` record, Document `CHEMBL1125699`, `PMID 1851845`, *J Med Chem* 1991):** Weak binding to **cysteinyl leukotriene receptor 1 (`CHEMBL5645`)** in guinea pig lung membranes (**`Ki = 7000.0 nM`**, `pChEMBL = 5.16`, `CHEMBL663193`).
- **Close Cousins (`sim70_count = 4`, `3` non-self):**
  - `CHEMBL4531256` (`sim = 72.7%`, `CHEMBL4418491`, 2018 patent): **human lysyl oxidase homolog 2 (`LOXL2`, `CHEMBL3714029`) inhibition (`IC50 < 300.0 nM`)** in CHO cells.
  - `CHEMBL340696` (`sim = 71.9%`, `PMID 10669566`): inactive on `CYSLTR1`.
  - `CHEMBL4595405` (`sim = 72.7%`): `0` bioactivity records.
- **Gaps:** `0` PubMed hits for `CHEMBL46362` alone; `PubChem PUG REST` returned `HTTP 503` during the audit window. **`0` CD38 (`CHEMBL4660`)**, `hERG`, `CYP450`, or human PK records.

---

## 4. CD38 Pocket Engagement, Docking & MD Assessment
- **Docking (AutoDock Vina):** Consensus **`-10.683 kcal/mol`** (`4XJT`: `-11.324 kcal/mol`; `4XJS`: `-10.043 kcal/mol`).
- **Pocket Contacts (`9` contacts, `5` polar):** `GLU146_A`, `LYS190_A`, `NA7402_A` (kept cofactor), `SER186_A`, `SER224_A`, `THR221_A`, `TRP125_A`, `TRP189_A`, `VAL187_A` — the chromone carboxylate forms `5` polar contacts across the catalytic NAD+ pocket.
- **MD (OpenMM, 37 °C):** **`STABLE_BINDER`**, mean ligand RMSD **`1.80 Å`**, mean interaction energy **`-20.38 kcal/mol`**.

---

## 5. Recommended Next Experiments
1. **Human recombinant CD38 NADase `IC50` assay** (epsilon-NAD⁺ / NGD⁺ readout +/- `0.01%` Triton X-100) — noting chromone/flavonoid scaffolds are privileged CD38 inhibitors.
2. **Counter-screen against human `LOXL2` and `CYSLTR1`** given `<300 nM` `LOXL2` activity in `72.7%` cousin `CHEMBL4531256`.
3. **Standard ADME/Safety panel:** `hERG`, `CYP450`, kinetic solubility (chromone-2-carboxylic acid), and plasma protein binding.