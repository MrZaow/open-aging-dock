# Scientific Audit Dossier: 15pgdh_CHEMBL48575 (`CHEMBL48575`)

**Target:** Human 15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (`15-PGDH`, gene `HPGD`, UniProt `P15428`, ChEMBL `CHEMBL1293255`)  
**Candidate:** `CHEMBL48575` | PubChem `CID 10270611` | Catalog (`max_phase = null`)  
**SMILES:** `O=C(NN1CCc2ccccc2C1)Oc1ccc(C(=O)c2ccccc2)cc1`  
**InChIKey:** `HUAIQRGCPXVBHD-UHFFFAOYSA-N`  
**Verdict:** **UNCERTAIN_NEEDS_DATA**

---

## 1. Executive Summary
`CHEMBL48575` is a 4-benzoylphenyl (3,4-dihydroisoquinolin-2(1H)-yl)carbamate (`C23H20N2O3`, `372.42 Da`) showing strong computational 15-PGDH docking (`-10.410 kcal/mol`; `9PFL` `-10.140`, `9PFM` `-10.680`) and `STABLE_BINDER` 37 °C MD (`1.971 Å`, `-34.27 kcal/mol`). Experimentally, it showed weak **`21.0%`** inhibition against recombinant human hormone-sensitive lipase (`HSL`, `CHEMBL3590`, PMID `15026062`). However, it sits directly inside a covalent/acylating carbazate HSL-inhibitor series where close analogs inhibit human HSL at **`19.0 nM`** (`CHEMBL48987`) and **`97.0 nM`** (`CHEMBL51075`), and it carries two MLSMR structural alerts (`Ketone 1029` from the benzophenone motif and `Hetero_hetero 1064` from the `N-N` carbazate linkage). Because its aryl carbamate ester can carbamoylate serine hydrolases/esterases and release 4-hydroxybenzophenone + an `N-amino-THIQ` hydrazide, and zero 15-PGDH, plasma-stability, hERG, or CYP data exist, **UNCERTAIN_NEEDS_DATA** is assigned.

---

## 2. Physicochemical & Structural Profile
Verified from ChEMBL (`CHEMBL48575`):
- **Formula / MW:** `C23H20N2O3`, `372.42 Da`
- **Lipophilicity / Polarity:** `ALogP = 3.98`, `PSA = 58.64 Å²`
- **H-bond / Flexibility:** `HBD = 1`, `HBA = 4`, `Rotatable bonds = 4`, `Aromatic rings = 3`
- **Drug-likeness:** `0` Lipinski Ro5 violations, `QED = 0.704` (ChEMBL `0.70`), `NP-likeness = -0.57`
- **Development Status:** Catalog compound (`max_phase = null`, `first_approval = null`, `withdrawn_flag = false`, `black_box_warning = 0`)
- **Structural Alerts (`2` ChEMBL alerts):**
  1. `MLSMR` **`Ketone`** (`alert_id: 1029`, priority `3`) — benzophenone diaryl ketone (potential phototoxicity).
  2. `MLSMR` **`Hetero_hetero`** (`alert_id: 1064`, priority `3`, SMARTS `*[N,S,O]-&!@[N,S,O][#6]`) — hydrazide/carbazate `N-N` bond coupled to an activated phenolic carbamate leaving group.

---

## 3. Verified Pharmacology, Off-Target & Series Analysis

### 3.1 Direct Bioactivity Data (`CHEMBL48575` / `CID 10270611`)
- **Human Hormone-Sensitive Lipase (`CHEMBL3590`, `Homo sapiens`, Document `CHEMBL1137968`, PMID `15026062`, 2004):** `Inhibition = 21.0%` (assay `CHEMBL695911` / PubChem `AID 90859`); `IC50` not tested (`AID 90858`).
- **15-PGDH (`CHEMBL1293255`) experimental data:** `0` records.

### 3.2 Close Structural Cousins (`>= 70%` Similarity in ChEMBL)
All five nearest neighbors originate from `CHEMBL1137968` (PMID `15026062`) and potently inhibit human HSL via active-site serine carbamoylation:
- **`CHEMBL48987` (`73.3%` sim):** HSL **`IC50 = 19.0 nM`** (`98%` inhibition).
- **`CHEMBL51075` (`72.3%` sim):** HSL **`IC50 = 97.0 nM`** (`97%` inhibition).
- **`CHEMBL45570` (`80.5%` sim):** HSL `IC50 = 205.0 nM`.
- **`CHEMBL45629` (`73.3%` sim):** HSL `IC50 = 360.0 nM` (`97%` inhibition).
- **`CHEMBL300955` (`76.1%` sim):** HSL `IC50 = 9,952.0 nM` (`57%` inhibition).

### 3.3 Safety & Chemical Liability Assessment
Activated `O-aryl carbazates` (`ArO-C(=O)-NH-NR2`) are prone to esterase/hydrolase-mediated cleavage in plasma and liver, releasing `4-hydroxybenzophenone` and hydrazine-class metabolites. Broad serine hydrolase off-target profiling (FAAH, MAGL, CES1/2, AChE) and plasma stability are essential before advancing.

---

## 4. 15-PGDH Pocket Engagement, Docking & MD Assessment
- **Docking (AutoDock Vina):** Consensus **`-10.410 kcal/mol`** (`9PFL`: `-10.140 kcal/mol`, `9PFM`: `-10.680 kcal/mol`), passing the `-9.74 kcal/mol` cutoff.
- **Contacted Residues (`16` contacts, `2` polar):** `ALA140_A, GLN147_A, GLN148_A, GLY184_A, ILE190_A, ILE194_A, ILE210_A, LEU139_A, LEU191_A, MET143_A`.
- **Molecular Dynamics (OpenMM, 37 °C):** **`STABLE_BINDER`**, mean RMSD **`1.971 Å`**, mean interaction energy **`-34.27 kcal/mol`**.

---

## 5. Recommended Next Experiments
1. **Human 15-PGDH enzymatic `IC50`** (with time-dependent pre-incubation check to distinguish reversible binding from carbamoylation).
2. **Mouse/human plasma hydrolytic stability** (monitoring `4-hydroxybenzophenone` release) and **serine-hydrolase ABPP / HSL / AChE / CES** counter-screen.
3. **hERG, CYP450, and Ames mutagenicity** (given the `N-N` hydrazide motif).
