# Scientific Audit Dossier: 15pgdh_CHEMBL32396 (CHEMBL32396)

**Target:** Human 15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (`15-PGDH`, gene `HPGD`, UniProt `P15428`, ChEMBL `CHEMBL1293255`)  
**Candidate:** `CHEMBL32396` | PubChem `CID 13079674`  
**Chemical Class:** 4-[[2-[4-(Benzyloxy)phenyl]ethyl]amino]benzoic acid (cetaben analogue)  
**Canonical SMILES:** `O=C(O)c1ccc(NCCc2ccc(OCc3ccccc3)cc2)cc1`  
**InChIKey:** `DHVPPWMQMNKCJK-UHFFFAOYSA-N`  
**Verdict:** **UNCERTAIN_NEEDS_DATA**

---

## 1. Executive Summary
`CHEMBL32396` is an alert-free (`0` ChEMBL structural alerts) *p*-aminobenzoic acid (cetaben) analogue that passes 15-PGDH computational docking (consensus **-10.611 kcal/mol**, beating the `-9.74 kcal/mol` pearl cutoff; **15** heavy-atom contacts including catalytic `SER138_A` and `NAD302_A`; 37 °C OpenMM MD **STABLE_BINDER**, mean RMSD **2.342 Å**, interaction energy **-30.45 kcal/mol**) with moderate novelty (`max_tanimoto = 0.3226`). However, all experimental data derive from a single **1983 hypolipidemic study** in rats (Albright et al., *J. Med. Chem.* 1983, `PMID 6604816`), where it showed weak `ACAT` inhibition (`18%`), no sterol lowering (`98–103%` of control), and modest triglyceride lowering (`70–84%` at `0.025–0.10%` diet), with **zero** 15-PGDH, hERG, CYP450, Ames, or cytotoxicity data. Given high flexibility (`8` rotatable bonds), `alogp = 4.62`, and complete absence of modern human safety/target data, **UNCERTAIN_NEEDS_DATA** is assigned.

---

## 2. Physicochemical & Structural Profile
Verified from ChEMBL (`CHEMBL32396`):
- **Formula / MW:** `C22H21NO3`, `347.41 Da`
- **Lipophilicity / Polarity:** `alogp = 4.62`, `TPSA = 58.56 Å²` (amphiphilic carboxylate + lipophilic tail)
- **H-bond / Flexibility:** `HBD = 2`, `HBA = 3`, `Rotatable bonds = 8` (high conformational entropy), `Aromatic rings = 3`
- **Drug-likeness:** `0` Lipinski Ro5 violations, `QED = 0.6242` (ChEMBL `0.62`), `NP-likeness = -0.68`
- **Development Status:** Preclinical catalog compound (`max_phase = null`, `withdrawn_flag = false`, `black_box_warning = 0`)
- **Structural Alerts:** **`0`** ChEMBL alerts across Dundee, Glaxo, BMS, MLSMR, and PAINS sets.

---

## 3. Verified Pharmacology, Off-Target & Series Analysis

### 3.1 Direct Bioactivity Data (`CHEMBL32396` / `CID 13079674`)
All 7 ChEMBL/PubChem records (`AID 31507, 175056, 175069, 175072, 175097, 175248, 175251`) come from Albright et al. (*J. Med. Chem.* 1983, Document `CHEMBL1122501`, `PMID 6604816`, "Potential antiatherosclerotic agents. 2. (Aralkylamino)- and (alkylamino) benzoic acid analogues of cetaben"):
- **Acyl-CoA:cholesterol acyltransferase (`ACAT`, `CHEMBL285`):** `18.0%` inhibition (`AID 31507`).
- **In vivo rat (`CHEMBL376`) serum sterol levels (`0.025–0.10%` of diet):** `100%`, `103%`, `98%` of control (inactive).
- **In vivo rat (`CHEMBL376`) serum triglyceride levels (`0.025–0.10%` of diet):** `70%`, `81%`, `84%` of control (weak/modest reduction).
- **Verified off-targets < 100 nM:** None.
- **15-PGDH (`CHEMBL1293255`) & Safety Data:** `0` 15-PGDH records; `0` hERG, CYP450, Ames, or cytotoxicity records.

### 3.2 Close Structural Cousins (>= 70% Tanimoto in ChEMBL)
All 4 ChEMBL cousins (`73.7–85.7%` similarity: `CHEMBL31343`, `CHEMBL443252`, `CHEMBL31843`, `CHEMBL27614`) originate from the same 1983 cetaben series (`PMID 6604816`), showing comparable in vivo lipid modulation in rats (`48–98%`) without modern enzyme/safety profiling.

### 3.3 Translational & Liability Considerations
Cetaben-class *p*-aminobenzoic acid amphiphiles carry potential **PPARα/peroxisome proliferator** or **fatty-acid-binding/mitochondrial uncoupling** risks at high systemic exposure, and the secondary *N*-aralkyl aniline + benzyl ether linker is susceptible to CYP-mediated *O*-debenzylation and *N*-dealkylation.

---

## 4. 15-PGDH Pocket Engagement, Docking & MD Assessment
- **Docking (AutoDock Vina 1.2.7):** Consensus **`-10.611 kcal/mol`** (`conf1_kcal = -10.762 kcal/mol` on `9PFL`, `conf2_kcal = -10.46 kcal/mol` on `9PFM`; `Δ = 0.302 kcal/mol`), beating the 15-PGDH pearl cutoff (`-9.74 kcal/mol`; target `AUROC = 0.7679`, `EF10 = 1.97`).
- **Contacted Residues (`15` heavy-atom contacts, `2` polar):** `ALA140_A, GLN148_A, GLY184_A, ILE190_A, ILE194_A, LEU139_A, MET143_A, NAD302_A, PHE185_A, SER138_A`. Directly contacts catalytic **Ser138** and cofactor **NAD302**, plus hydrophobic channel anchors (`Leu139`, `Ala140`, `Met143`, `Gln148`, `Phe185`, `Ile190`, `Ile194`).
- **Molecular Dynamics (37 °C OpenMM):** `STABLE_BINDER`, mean RMSD = **`2.342 Å`**, interaction energy = **`-30.45 kcal/mol`**.

---

## 5. Recommended Next Experiments
1. **15-PGDH enzymatic assay:** Measure human recombinant 15-PGDH `IC50` (monitoring detergent sensitivity to rule out amphiphilic carboxylate micelle/aggregation effects).
2. **Metabolic & nuclear receptor panel:** Test human microsome/hepatocyte stability (*O*-debenzylation risk), PPARα/γ activation, and CYP2C9/3A4 inhibition.
3. **Safety screen:** Run HepG2 cytotoxicity, mitochondrial respiration (Seahorse), and `hERG`.