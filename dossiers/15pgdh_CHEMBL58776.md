# Scientific Audit Dossier: 15pgdh_CHEMBL58776 (CHEMBL58776)

**Target:** Human 15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (`15-PGDH` / `HPGD`, UniProt `P15428`, ChEMBL `CHEMBL1293255`)  
**Candidate:** `CHEMBL58776` | PubChem `CID 20142720`  
**Chemical Class:** Thiazolidine-2,4-dione (TZD / glitazone) tetralone derivative  
**Canonical SMILES:** `O=C1NC(=O)C(Cc2ccc3c(c2)CCC(Cc2ccccc2)C3=O)S1`  
**InChIKey:** `GQSUDXNKQFXKOH-UHFFFAOYSA-N`  
**Verdict:** **UNCERTAIN_NEEDS_DATA**

---

## 1. Executive Summary
`CHEMBL58776` scores strongly on 15-PGDH (`consensus = -10.835 kcal/mol` vs `-9.74 kcal/mol` pearl cutoff; OpenMM 37 °C `STABLE_BINDER`, mean RMSD `2.021 Å`, interaction energy `-31.63 kcal/mol`; `QED = 0.8997`, `max_tanimoto = 0.2329`). However, live ChEMBL/PubMed interrogation reveals **zero** 15-PGDH data, **zero** nM biochemical assays, and **3 in vivo mouse glucose-normalization records** (`39%`, `47%`, `54%`) from a 1992 TZD euglycemic screen (`CHEMBL1126043`, `PMID 1588563`). It shares **64.3% Tanimoto similarity** with **englitazone** (`CHEMBL17669`, Phase 2 PPAR-gamma agonist), carries **2 ChEMBL structural alerts** (`Dundee - thioester`, `MLSMR - Ketone`), and is an unspecified mixture of **4 diastereomers/stereoisomers** (`UHFFFAOYSA-N`) with epimerizable stereocenters. Assigned **UNCERTAIN_NEEDS_DATA** pending 15-PGDH enzymatic validation and PPAR-gamma/off-target counter-screening.

---

## 2. Physicochemical & Structural Profile
Verified from ChEMBL (`CHEMBL58776`) and PubChem (`CID 20142720`):
- **Formula / MW:** `C21H19NO3S`, `365.45 Da`
- **Lipophilicity / Polarity:** ChEMBL `alogp = 3.57` (PubChem `XLogP = 4.2`), ChEMBL `psa = 63.24 Å²` (PubChem `TPSA = 88.5 Å²` including TZD S)
- **H-bond / Flexibility:** `HBD = 1`, `HBA = 4`, `Rotatable bonds = 4`, `Aromatic rings = 2`, `0` Lipinski Ro5 violations, `QED = 0.90`
- **Stereochemistry:** Unspecified at both the TZD C5 and tetralone C6 stereocenters (`UHFFFAOYSA-N`, 4 stereoisomers), both bearing epimerizable alpha-carbonyl protons.
- **Structural Alerts (2 in ChEMBL):** `Dundee - thioester` (TZD ring motif) and `MLSMR - Ketone` (tetralone carbonyl); `0` PAINS alerts.
- **Development Status:** Preclinical catalog compound (`max_phase = null`, `mechanisms = []`).

---

## 3. Verified Pharmacology, Off-Target & Series Analysis
- **Direct ChEMBL Bioactivity (`3` records, all `CHEMBL1126043` / `PMID 1588563`, *J. Med. Chem.* 1992):**
  - `Mus musculus` glucose `Normalization = 39.0%`, `47.0%`, `54.0%` ("Novel thiazolidine-2,4-diones as potent euglycemic agents").
  - **0 nM biochemical records**, **0 15-PGDH records**, **0 hERG/CYP/safety records**.
- **Nearest ChEMBL Cousins (`>=60%` similarity, `0` at `>=70%`):**
  - `CHEMBL17669` (**ENGLITAZONE**, `64.3%` similarity, Phase 2) and `CHEMBL3989578` (**ENGLITAZONE SODIUM**, `64.3%`): `73–90%` mouse glucose normalization and 3T3-L1 glucose transport stimulation.
- **Translational / Geriatric Risk:**
  - The TZD glitazone scaffold is historically associated with PPAR-gamma agonism (fluid retention/edema, congestive heart failure exacerbation, weight gain, bone mineral density loss) and idiosyncratic hepatotoxicity, which are critical safety liabilities for chronic anti-aging use in older adults.
  - Note also that 15-PGDH itself shares structural pockets with TZD-like carboxylate/dicarbonyl mimics, so direct biochemical separation from PPAR-gamma is essential.

---

## 4. 15-PGDH Docking & MD Assessment
- **Docking (AutoDock Vina):** Consensus **`-10.835 kcal/mol`** (`9PFL = -10.361 kcal/mol`, `9PFM = -11.309 kcal/mol`; `Δ = 0.948 kcal/mol`), exceeding cutoff `-9.74 kcal/mol` (`AUROC = 0.7679`, `EF10 = 1.97`).
- **Pocket Contacts (`16` total, `2` polar):** `ALA140_A, GLN148_A, GLY184_A, ILE190_A, ILE194_A, LEU139_A, LEU191_A, NAD301_A, PHE185_A, PRO183_A` (engages cofactor `NAD301_A` and catalytic triad vicinity `Gly184/Phe185/Gln148`).
- **MD (37 °C OpenMM):** `STABLE_BINDER`, mean RMSD = **`2.021 Å`**, interaction energy = **`-31.63 kcal/mol`**.

---

## 5. Recommended Next Experiments
1. **Human 15-PGDH enzymatic `IC50`** assay (vs. `SW033291` control) to determine whether binding translates to inhibition.
2. **PPAR-gamma transactivation / binding counter-screen** (`IC50`/`EC50` at `0.01–10 µM`) to quantify glitazone off-target risk.
3. **Chiral separation & hERG/hepatocyte cytotoxicity** if 15-PGDH potency is confirmed (< 1 µM) without PPAR-gamma activation.