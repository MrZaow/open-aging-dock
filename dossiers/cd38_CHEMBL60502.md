# Scientific Audit Dossier: cd38_CHEMBL60502 (CHEMBL60502)

**Target:** Human ADP-ribosyl cyclase/cyclic ADP-ribose hydrolase 1 (`CD38`, gene `CD38`, UniProt `P28907`, ChEMBL `CHEMBL4660`)  
**Candidate:** `CHEMBL60502` (`Catalog` compound, `max_phase = null`) | PubChem unavailable (`HTTP 503` during audit)  
**Canonical SMILES:** `O=C(c1ccc(F)cc1)N1CCC(N2C(=O)CCc3ccccc32)CC1`  
**InChIKey:** `JYBCTNZEOLJGAZ-UHFFFAOYSA-N`  
**Verdict:** **UNCERTAIN_NEEDS_DATA**

---

## 1. Executive Summary
`CHEMBL60502` is a clean, drug-like `1-[1-(4-fluorobenzoyl)piperidin-4-yl]-3,4-dihydroquinolin-2(1H)-one` catalog small molecule (`QED = 0.831`, `0` Lipinski violations, `0` ChEMBL structural alerts) that passes the CD38 AutoDock Vina pearl cutoff (`-10.648 kcal/mol` vs. `-10.48 kcal/mol`) and achieves **`STABLE_BINDER`** status in 37 °C OpenMM molecular dynamics (**`1.83 Å`** mean ligand RMSD, **`-26.9 kcal/mol`** mean interaction energy). However, experimental validation is virtually absent: only **2** ChEMBL bioactivity records exist (`rat V1a IC50 = 1,400 nM`, `rat V2 IC50 > 100,000 nM`, `PMID 8393113`), with **zero** CD38 enzymatic measurements, **zero** human receptor/hERG/CYP/cytotoxicity data, and **zero** clinical trials or PubMed citations for this specific ID. Consequently, **`UNCERTAIN_NEEDS_DATA`** is assigned pending CD38 biochemical confirmation and human V1a/hERG/ADMET counter-screening.

---

## 2. Physicochemical & Structural Profile
Verified from ChEMBL (`CHEMBL60502`):
- **Formula / MW:** `C21H21FN2O2`, `352.41 Da`
- **Lipophilicity / Polarity:** `ALogP = 3.41`, `TPSA = 40.62 Å²`
- **H-bond / Flexibility:** `HBD = 0`, `HBA = 2`, `Rotatable bonds = 2`, `Aromatic rings = 2`
- **Drug-likeness & Status:** `0` Lipinski Ro5 violations, `QED = 0.831` (`0.83` ChEMBL weighted), `NP-likeness = -1.24`, `max_phase = null`, `withdrawn_flag = false`, `black_box_warning = 0`
- **Structural Alerts:** `0` ChEMBL alerts (`compound_structural_alert` returned `0` hits). Note that `TPSA = 40.62 Å²` with `HBD = 0` and `ALogP = 3.41` strongly predicts passive blood-brain barrier permeability, warranting CNS exposure assessment for a peripheral/systemic CD38 program.

---

## 3. Verified Pharmacology, Off-Target & Series Analysis
- **CD38 (`CHEMBL4660`) experimental records:** `0` in ChEMBL (`2` total records), `0` PubMed hits, `0` ClinicalTrials.gov studies.
- **Direct Bioactivity (`CHEMBL1126733`, *J. Med. Chem.* 1993, `PMID 8393113`):**
  - **Rat Vasopressin V1a receptor (`CHEMBL2868`):** `IC50 = 1,400.0 nM` (`1.4 µM`, `pChEMBL = 5.85`, assay `CHEMBL821118`).
  - **Rat Vasopressin V2 receptor (`CHEMBL3766`):** `IC50 > 100,000.0 nM` (`> 100 µM`, assay `CHEMBL817092`).
- **Close Structural Cousins (`>= 70%` Tanimoto in ChEMBL, `8` neighbors, all from `PMID 8393113`):**
  - `CHEMBL59947` (`82.2%` sim): rat V1a `IC50 = 1,900 nM`, V2 `> 50,000 nM`.
  - `CHEMBL60054` (`80.9%` sim): rat V1a `IC50 = 1,300 nM`, V2 `> 100,000 nM`.
  - `CHEMBL59896` (`79.2%` sim) & `CHEMBL431159` (`79.2%` sim): rat V1a **`IC50 = 500.0 nM`**; `CHEMBL431159` V2 `IC50 = 73,000 nM`.
  - `CHEMBL64811` (`79.2%` sim): rat V1a `IC50 = 1,200 nM`, V2 `78,000 nM`.
- **Safety / ADMET Gaps:** Zero experimental data for human `V1a` (`AVPR1A`), `hERG` (`CHEMBL240`), `CYP450` inhibition, cytotoxicity, or microsomal stability (tertiary benzamide/piperidine motifs are prone to CYP-mediated N-dealkylation/hydroxylation).

---

## 4. CD38 Pocket Engagement, Docking & MD Assessment
- **Docking (AutoDock Vina):** Consensus **`-10.648 kcal/mol`** (`4XJT`: `-10.482 kcal/mol`, `4XJS`: `-10.813 kcal/mol`; tight spread `0.331 kcal/mol`), beating the CD38 pearl cutoff (`-10.48 kcal/mol`; target `AUROC = 0.7128`, `EF10 = 2.46`). `max_tanimoto = 0.1585` confirms scaffold novelty vs. known CD38 actives.
- **Contacted Residues (`8` contacts, `1` polar):** `GLU146_A, HSX402_A, LYS129_A, LYS190_A, SER186_A, THR221_A, TRP125_A, TRP189_A`, engaging core NAD⁺-pocket aromatic/polar anchors (`Trp125`, `Trp189`, `Thr221`, `Glu146`).
- **Molecular Dynamics (37 °C OpenMM):** **`STABLE_BINDER`**, mean ligand RMSD = **`1.83 Å`**, mean protein-ligand interaction energy = **`-26.9 kcal/mol`**.

---

## 5. Recommended Next Experiments
1. **CD38 enzymatic validation:** Measure human recombinant CD38 NAD⁺ hydrolase and cyclase `IC50` (with and without `0.01%` Triton X-100).
2. **Human GPCR & safety panel:** Counter-screen human `AVPR1A` (V1a), `OXTR`, `hERG` patch-clamp, and `CYP3A4/2D6/2C9`.
3. **ADMET profiling:** Evaluate aqueous solubility, human hepatocyte/microsomal stability, and MDR1-MDCK efflux/BBB permeability.