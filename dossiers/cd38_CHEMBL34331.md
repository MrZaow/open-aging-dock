# Scientific Audit Dossier: cd38_CHEMBL34331 (`CHEMBL34331`)

**Target:** Human ADP-ribosyl cyclase/cyclic ADP-ribose hydrolase 1 (`CD38`, UniProt `P28907`, ChEMBL `CHEMBL4660`)  
**Candidate:** `CHEMBL34331` (2D-identical to `CHEMBL590635` / `SHINFLAVANONE`) | Phase: `Catalog` (`ChEMBL37`)  
**SMILES:** `CC(C)=CCc1cc(C2CC(=O)c3ccc4c(c3O2)C=CC(C)(C)O4)ccc1O` | **InChIKey:** `NEIURIYDQMKXIG-UHFFFAOYSA-N` | **PubChem CID:** `10340350`  
**Verdict:** **UNCERTAIN_NEEDS_DATA**

---

## 1. Executive Summary
`CHEMBL34331` is a prenylated pyranoflavanone (racemic/unspecified stereocenter; 2D-identical to `SHINFLAVANONE`, `CHEMBL590635`) that passes both CD38 docking and OpenMM molecular dynamics benchmarks: ensemble Vina consensus **`-11.012 kcal/mol`** (`4XJT`: **`-11.246 kcal/mol`**, `4XJS`: **`-10.778 kcal/mol`**, beating the `-10.48 kcal/mol` pearl cutoff by `0.532 kcal/mol`), **`7` pocket contacts (`2` polar)**, and **`STABLE_BINDER`** MD stability (mean RMSD **`1.339 Å`**, mean interaction energy **`-30.43 kcal/mol`**). While flavonoids are a recognized CD38 inhibitor chemotype, `CHEMBL34331` carries **no direct CD38 experimental data**, high lipophilicity (`ALogP = 5.79`, `1` Ro5 violation), **`3` ChEMBL structural alerts** (`Dundee #110 isolated alkene`, `BMS #232 flavanoid`, `MLSMR #1029 Ketone`), and documented cytotoxicity/off-target activity (`CC50 = 16.8 ug/mL` in osteoclasts; `SHINFLAVANONE` `PTP1B` `IC50 = 5,000 nM`). Consequently, **UNCERTAIN_NEEDS_DATA** is assigned pending CD38 enzymatic validation and counter-screening.

---

## 2. Physicochemical & Structural Profile
Verified from ChEMBL molecule record (`CHEMBL34331`) and PubChem (`CID 10340350`):
- **Formula / MW:** `C25H26O4` / `390.48 Da` (`QED = 0.6739`, `max_tanimoto = 0.1277` vs. known CD38 actives).
- **Lipophilicity & Polarity:** `ALogP = 5.79` (PubChem `XLogP = 5.4`), `TPSA = 55.76 Å²`, `HBD = 1`, `HBA = 4`, `RTB = 3`, `2` aromatic rings, `1` Lipinski Ro5 violation (`ALogP > 5`).
- **Structural Alerts (`3` ChEMBL alerts):** Dundee `#110` (`isolated alkene` — prenyl olefin), BMS `#232` (`flavanoid`), MLSMR `#1029` (`Ketone`). Polyphenolic/flavanone scaffolds require detergent-controlled enzymatic assays to rule out colloidal aggregation or redox/fluorescence interference.

---

## 3. ChEMBL, PubChem & Literature Evidence
- **`CHEMBL34331` Activities (`10` records, `PMID 10360751`, 1999):** Tested in phenotypic osteoclast-like cell (OCL) bone resorption pit assays induced by 1-alpha,25-dihydroxyvitamin D3: `IC50 = 0.7 ug/mL` (`48.3%` at `0.37 ug/mL`, `54.1%` at `1.11 ug/mL`, `62.2%` at `3.33 ug/mL`, `78.1%` at `10.0 ug/mL`) and osteoclast cytotoxicity **`CC50 = 16.8 ug/mL`** (`~43 uM`).
- **PubChem BioAssays (`CID 10340350`):** `10` recorded bioassays (`0` active).
- **2D-Identical Stereoisomer (`CHEMBL590635` / `SHINFLAVANONE`, `12` activities):** Inhibits human tyrosine-protein phosphatase `PTP1B` (`CHEMBL335`) with **`IC50 = 5,000 nM`** (`62.6%` inhibition, `PMID 28140583`), weak tyrosinase (`3.2%`), and tested on `PPAR-gamma` (`CHEMBL235`, `PMID 20022509`).
- **Close Analog (`CHEMBL2437376`, `72.7%` Tanimoto):** Cytotoxic in `MCF7` (`IC50 = 12,930 nM`) and `SW480` (`IC50 = 9,840 nM`, `PMID 28522265`).
- **CD38 & ADME Gaps:** `0` CD38 (`CHEMBL4660`) measurements, `0` hERG/CYP/PK data.

---

## 4. CD38 Pocket Engagement, Docking & MD Assessment
- **Docking (AutoDock Vina):** Consensus **`-11.012 kcal/mol`** (`4XJT`: `-11.246 kcal/mol`; `4XJS`: `-10.778 kcal/mol`, `Δ = 0.468 kcal/mol`).
- **Pocket Contacts (`7` contacts, `2` polar):** `LYS129_A`, `LYS190_A`, `NA7402_A` (kept cofactor), `SER186_A`, `THR221_A`, `TRP189_A`, `VAL185_A`. Engages the nicotinamide/ribosyl binding groove (`TRP189_A`, `SER186_A`, `THR221_A`) adjacent to `NA7402_A`.
- **MD (OpenMM, 37 °C):** **`STABLE_BINDER`**, mean ligand RMSD **`1.339 Å`**, mean interaction energy **`-30.43 kcal/mol`**.

---

## 5. Recommended Next Experiments
1. **Chiral resolution / synthesis** (`>95%` purity) comparing racemic `CHEMBL34331` vs. `(2S)-shinflavanone`.
2. **Human recombinant CD38 NADase `IC50` assay** (epsilon-NAD⁺ or NGD⁺ fluorometric assay +/- `0.01%` Triton X-100 to exclude aggregation) + cellular `NAD+` rescue in macrophages/hepatocytes.
3. **Selectivity & safety profiling:** `PTP1B` counter-screen, `hERG`, `CYP3A4/2C9/2D6`, and kinetic aqueous solubility (given `ALogP = 5.79`).