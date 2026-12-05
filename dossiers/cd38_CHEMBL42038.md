# Scientific Audit Dossier: cd38_CHEMBL42038 (CHEMBL42038)

**Target:** Human ADP-ribosyl cyclase/cyclic ADP-ribose hydrolase 1 (`CD38`, UniProt `P28907`, ChEMBL `CHEMBL4660`)  
**Candidate:** `CHEMBL42038` | PubChem `CID 15489226`  
**Chemical Class:** 5-C-substituted 20(S)-camptothecin analogue (5-(2-oxo-2-(pyrrolidin-1-yl)ethyl)-20(S)-camptothecin)  
**Canonical SMILES:** `CC[C@@]1(O)C(=O)OCc2c1cc1n(c2=O)C(CC(=O)N2CCCC2)c2cc3ccccc3nc2-1`  
**InChIKey:** `JKMXNZYZNVMRDB-GHZUAHJPSA-N`  
**Verdict:** **REJECTED_CLINICAL_SAFETY**

---

## 1. Executive Summary
Although `CHEMBL42038` scores strongly in computational CD38 docking (consensus **-11.644 kcal/mol**, beating the `-10.48 kcal/mol` pearl cutoff; 37 °C OpenMM MD **STABLE_BINDER**, mean RMSD **1.123 Å**, interaction energy **-29.76 kcal/mol**) with low 2D similarity to known CD38 actives (`max_tanimoto = 0.1624`), it is a **5-C-substituted 20(S)-camptothecin derivative** with **verified sub-micromolar pan-tumor cytotoxicity** across six human cancer cell lines (`GI50 = 210–790 nM`, Subrahmanyam et al., *Bioorg. Med. Chem. Lett.* 1999, `PMID 10397491`). Camptothecin analogues act via stabilization of the **Topoisomerase I–DNA cleavage complex**, causing replication-dependent DNA double-strand breaks, genotoxicity, myelosuppression, and GI toxicity. Because a cytotoxic/genotoxic antineoplastic agent is fundamentally incompatible with chronic geroprotective CD38 inhibition, **REJECTED_CLINICAL_SAFETY** is assigned.

---

## 2. Physicochemical & Structural Profile
Verified from ChEMBL (`CHEMBL42038`):
- **Formula / MW:** `C26H25N3O5`, `459.50 Da`
- **Lipophilicity / Polarity:** `alogp = 2.63`, `TPSA = 101.73 Å²`
- **H-bond / Flexibility:** `HBD = 1`, `HBA = 7`, `Rotatable bonds = 3`, `Aromatic rings = 3`
- **Drug-likeness:** `0` Lipinski Ro5 violations, `QED = 0.6045` (ChEMBL `0.60`), `NP-likeness = 0.16`
- **Development Status:** Preclinical catalog compound (`max_phase = null`, `withdrawn_flag = false`, `black_box_warning = 0`)
- **Structural Alerts (2 ChEMBL MLSMR alerts):** `alert_id = 1030` (`Ester`, `[#6]-C(=O)O-[#6]`, priority 3) and `alert_id = 1057` (`Dye 2`, `OCccCO`, priority 3), reflecting the labile 20(S)-α-hydroxylactone E-ring essential for Topoisomerase I poisoning.

---

## 3. Verified Pharmacology, Cytotoxicity & Series Analysis

### 3.1 Direct Bioactivity Data (`CHEMBL42038` / `CID 15489226`)
All 7 ChEMBL bioactivity records (matched in PubChem `AID 10041`, `57904`, `81349`, `103921`, `147800`, `200781`, `214578`) derive from Subrahmanyam et al. (*Bioorg. Med. Chem. Lett.* 1999, 9:1633, Document `CHEMBL1131745`, `PMID 10397491`):
- **ACHN (Renal carcinoma, `CHEMBL614519`):** `GI50 = 210 nM` (`0.21 µM`, `AID 10041`)
- **HOP-62 (Non-small cell lung cancer, `CHEMBL614643`):** `GI50 = 290 nM` (`0.29 µM`, `AID 81349`)
- **UACC-62 (Melanoma, `CHEMBL614610`):** `GI50 = 410 nM` (`0.41 µM`, `AID 214578`)
- **DU-145 (Prostate carcinoma, `CHEMBL613508`):** `GI50 = 450 nM` (`0.45 µM`, `AID 57904`)
- **OVCAR-8 (Ovarian carcinoma, `CHEMBL612555`):** `GI50 = 760 nM` (`0.76 µM`, `AID 147800`)
- **NCI/ADR-RES / MCF-7/ADR (Multidrug-resistant breast, `CHEMBL613829`):** `GI50 = 790 nM` (`0.79 µM`, `AID 103921`)
- **SF-268 (CNS glioma, `CHEMBL613977`):** Inconclusive / ND (`AID 200781`)
- **CD38 (`CHEMBL4660`) experimental activity:** `0` records.

### 3.2 Close Structural Cousins (>= 70% Tanimoto in ChEMBL)
14 close 5-C-substituted 20(S)-camptothecin cousins from the same cytotoxicity series (`CHEMBL1131745`, `PMID 10397491`) corroborate potent antiproliferative activity:
- `CHEMBL43538` (`98.5%` sim): `DU-145 GI50 = 320 nM`, `UACC-62 = 330 nM`, `ACHN = 340 nM`, `HOP-62 = 530 nM`, `SF-268 = 650 nM`.
- `CHEMBL355108` (`77.9%` sim): `HOP-62 GI50 = 130 nM`, `UACC-62 = 300 nM`.
- `CHEMBL46904` (`82.4%` sim): `ACHN GI50 = 3,030 nM`, `UACC-62 = 3,540 nM`, `DU-145 = 3,920 nM`.

### 3.3 Mechanism & Safety Disqualification
The intact **20(S)-camptothecin pentacyclic scaffold** containing the α-hydroxy-δ-lactone E-ring is a canonical **Topoisomerase I poison** that induces replication-fork collapse and chromosomal breakage in proliferating cells (hematopoietic marrow, intestinal epithelium). Retaining activity even in P-gp-overexpressing `NCI/ADR-RES` cells (`GI50 = 790 nM`) confirms broad cellular cytotoxicity. It cannot be safely repurposed for chronic NAD⁺ preservation in aging.

---

## 4. CD38 Pocket Engagement, Docking & MD Assessment
- **Docking (AutoDock Vina 1.2.7):** Consensus **`-11.644 kcal/mol`** (`conf1_kcal = -12.033 kcal/mol` on `4XJT`, `conf2_kcal = -11.255 kcal/mol` on `4XJS`), exceeding the CD38 pearl cutoff (`-10.48 kcal/mol`; target `AUROC = 0.7128`, `EF10 = 2.46`).
- **Contacted Residues (`10` heavy-atom contacts, `3` polar):** `ASP155_A, GLU146_A, LYS129_A, LYS190_A, NA7402_A, SER186_A, THR221_A, TRP125_A, TRP189_A, VAL185_A`. The planar camptothecin core stacks well with aromatic NAD⁺-site anchors **Trp125** and **Trp189** and contacts **Thr221** and **Glu146/Asp155**, though catalytic **Glu226** is absent from the contact list.
- **Molecular Dynamics (37 °C OpenMM):** `STABLE_BINDER`, mean RMSD = **`1.123 Å`**, mean interaction energy = **`-29.76 kcal/mol`**.

---

## 5. Final Recommendation
**Do not advance (`REJECTED_CLINICAL_SAFETY`).** Strong pocket complementarity is a planar-aromatic stacking artifact of the camptothecin core and cannot overcome verified `210–790 nM` pan-tumor cytotoxicity (`PMID 10397491`) and Topoisomerase I genotoxic liability.