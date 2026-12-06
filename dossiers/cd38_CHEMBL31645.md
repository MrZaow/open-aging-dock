# Scientific Audit Dossier: cd38_CHEMBL31645 (`CHEMBL31645`)

**Target:** Human ADP-ribosyl cyclase/cyclic ADP-ribose hydrolase 1 (`CD38`, UniProt `P28907`, ChEMBL `CHEMBL4660`)  
**Candidate:** `CHEMBL31645` (`PubChem CID 44279260`) | Phase: `Catalog` (`ChEMBL37`)  
**SMILES:** `O=C(c1ccc2[nH]ccc2n1)N1CCC(N2C(=O)OCc3ccccc32)CC1` | **InChIKey:** `JYLJKYYZLQWHGN-UHFFFAOYSA-N`  
**Verdict:** **UNCERTAIN_NEEDS_DATA**

---

## 1. Executive Summary
`CHEMBL31645` is a compact, drug-like `1H-pyrrolo[2,3-b]pyridine` (7-azaindole) / benzoxazinone-piperidine derivative that passes both the CD38 ensemble docking and OpenMM molecular dynamics benchmarks: Vina consensus **`-10.966 kcal/mol`** (`4XJT`: **`-11.379 kcal/mol`**, `4XJS`: **`-10.554 kcal/mol`**, beating the `-10.48 kcal/mol` pearl cutoff by `0.486 kcal/mol`), **`10` pocket contacts (`4` polar)**, and **`STABLE_BINDER`** MD stability (mean RMSD **`1.071 Å`**, mean interaction energy **`-26.52 kcal/mol`**). Chemically, it is clean (**`0` ChEMBL structural alerts**, **`0` Lipinski Ro5 violations**, `QED = 0.7441`, `ALogP = 3.32`). However, `CHEMBL31645` has **zero CD38 experimental data**, **zero ChEMBL analogs at `>=70%` Tanimoto similarity** (`sim70_count = 1`, self only), and a single documented bioactivity as a **human oxytocin receptor (`OXTR`) ligand** (`Ki = 794.33 nM`, `PMID 11992786`). **UNCERTAIN_NEEDS_DATA** is assigned pending direct CD38 NADase validation and `OXTR` selectivity profiling.

---

## 2. Physicochemical & Structural Profile
Verified from ChEMBL (`CHEMBL31645`) and PubChem (`CID 44279260`):
- **Formula / MW:** `C21H20N4O3` / `376.42 Da` (`28` heavy atoms; `max_tanimoto = 0.1648` vs. known CD38 actives).
- **Drug-Likeness & Polarity:** `QED = 0.7441` (`0.74` ChEMBL weighted), `ALogP = 3.32` (PubChem `XLogP = 2.4`), `TPSA = 78.53 Å²` (`78.5 Å²` PubChem), `HBD = 1`, `HBA = 4`, `RTB = 2`, `3` aromatic rings, **`0` Lipinski Ro5 violations**.
- **Structural Alerts (`0`):** Clean across ChEMBL alert sets (no PAINS, Dundee, BMS, or MLSMR flags). The cyclic carbamate (`1,4-dihydro-2H-3,1-benzoxazin-2-one`) and 7-azaindole carboxamide avoid reactive electrophiles or planar PAH intercalators.

---

## 3. ChEMBL, PubChem & Literature Evidence
- **ChEMBL (`CHEMBL31645`, `1` activity record) & PubChem (`CID 44279260`, `1 / 1` active assay `AID 151808`):** Displaces `[3H]oxytocin` from **human oxytocin receptor (`OXTR`, `CHEMBL2049`)** with **`Ki = 794.33 nM`** (`pChEMBL = 6.10`, `Log Ki = -6.1`; `LE = 0.30`, `LLE = 2.78`, `BEI = 16.21`) in Wyatt et al., *Bioorg Med Chem Lett* 2002 (`CHEMBL1135944`, `PMID 11992786`).
- **Structural Novelty (`sim70`):** Zero non-self ChEMBL compounds at `>=70%` Tanimoto similarity (`sim70_count = 1`), indicating an underexplored medicinal chemistry neighborhood.
- **CD38 & ADME Gaps:** `0` CD38 (`CHEMBL4660`) measurements, `0` hERG, CYP450, aqueous solubility, or in vivo PK records.

---

## 4. CD38 Pocket Engagement, Docking & MD Assessment
- **Docking (AutoDock Vina):** Consensus **`-10.966 kcal/mol`** (`4XJT`: `-11.379 kcal/mol`; `4XJS`: `-10.554 kcal/mol`, `Δ = 0.825 kcal/mol`).
- **Pocket Contacts (`10` contacts, `4` polar):** `ASP155_A`, `ASP156_A`, `GLU146_A`, `LYS129_A`, `NA7402_A` (kept cofactor), `SER186_A`, `THR221_A`, `TRP125_A`, `TRP189_A`, `VAL185_A`. The 7-azaindole/carbamate scaffold forms polar contacts across the catalytic `GLU146_A`/`ASP155_A`/`SER186_A`/`THR221_A` floor while packing against `TRP125_A` and `TRP189_A`.
- **MD (OpenMM, 37 °C):** **`STABLE_BINDER`**, mean ligand RMSD **`1.071 Å`**, mean interaction energy **`-26.52 kcal/mol`**.

---

## 5. Recommended Next Experiments
1. **Human recombinant CD38 NADase `IC50` assay** (epsilon-NAD⁺ or NGD⁺ readout +/- `0.01%` Triton X-100) and cellular `NAD+` rescue in primary macrophages.
2. **Oxytocin receptor (`OXTR`) selectivity & functional assay** (G-protein/Ca2+ agonism vs. antagonism) to assess whether `794 nM` `OXTR` affinity poses an endocrine/uterine/CNS off-target liability.
3. **Standard ADME/Safety panel:** `hERG`, `CYP3A4/2D6/2C9`, kinetic solubility, and hepatocyte metabolic stability (checking benzoxazinone carbamate hydrolysis).