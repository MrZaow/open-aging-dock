# Scientific Audit Dossier: 15pgdh_CHEMBL52708 (CHEMBL52708)

**Target:** Human 15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (`15-PGDH`, gene `HPGD`, UniProt `P15428`, ChEMBL `CHEMBL1293255`)  
**Candidate:** `CHEMBL52708` | PubChem `CID 14459953`  
**Chemical Class:** *meta*-Chloro-chalcone / 2,4-thiazolidinedione (TZD) hybrid (`5-[4-[(E)-3-(3-chlorophenyl)prop-2-enoyl]benzyl]-1,3-thiazolidine-2,4-dione`)  
**Canonical SMILES:** `O=C1NC(=O)C(Cc2ccc(C(=O)/C=C/c3cccc(Cl)c3)cc2)S1`  
**InChIKey:** `BERCBFMROYGLHD-RMKNXTFCSA-N`  
**Verdict:** **REJECTED_CLINICAL_SAFETY**

---

## 1. Executive Summary
`CHEMBL52708` achieves a passing computational 15-PGDH docking score (consensus **-10.632 kcal/mol**, exceeding the `-9.74 kcal/mol` pearl cutoff; 37 °C OpenMM MD **STABLE_BINDER**, mean RMSD **1.522 Å**, interaction energy **-31.64 kcal/mol**) with low similarity to known 15-PGDH actives (`max_tanimoto = 0.2564`). However, like its close series analogue `CHEMBL51813` (from the same 1992 TZD euglycemic campaign, Hulin et al., *J. Med. Chem.* 1992, `PMID 1588563`), `CHEMBL52708` contains an **unhindered α,β-unsaturated chalcone Michael acceptor** (`C=CC(=O)`) triggering **Dundee priority-4 `Michael acceptor` (`alert_id: 113`)**, **MLSMR `vinyl michael acceptor1` (`1069`)**, and **`Dye 9` (`1053`)**, fused to a **2,4-thiazolidinedione glitazone headgroup** (`Dundee thioester alert_id: 154`). Because this unhindered electrophilic Michael acceptor poses a **fatal covalent thiol-reactivity and PAINS liability** (compounded by TZD DILI class risk) unsuitable for chronic aging therapy, **REJECTED_CLINICAL_SAFETY** is assigned.

---

## 2. Physicochemical & Structural Profile
Verified from ChEMBL (`CHEMBL52708`):
- **Formula / MW:** `C19H14ClNO3S`, `371.85 Da`
- **Lipophilicity / Polarity:** `alogp = 4.13`, `TPSA = 63.24 Å²`
- **H-bond / Flexibility:** `HBD = 1`, `HBA = 4`, `Rotatable bonds = 5`, `Aromatic rings = 2`
- **Drug-likeness:** `0` Lipinski Ro5 violations, `QED = 0.6337` (ChEMBL `0.63`), `NP-likeness = -0.35`
- **Development Status:** Preclinical catalog compound (`max_phase = null`, `withdrawn_flag = false`, `black_box_warning = 0`)
- **Structural Alerts (5 ChEMBL alerts):**
  1. `Dundee` priority 4 (`alert_id: 113`): **`Michael acceptor`** (`C=!@CC=[O,S]`)
  2. `Dundee` priority 4 (`alert_id: 154`): **`thioester`** (`SC=O`, on the 2,4-thiazolidinedione ring)
  3. `MLSMR` priority 3 (`alert_id: 1069`): **`vinyl michael acceptor1`** (`[#6]-[CH1]=C-C(=O)[#6,#7,#8]`)
  4. `MLSMR` priority 3 (`alert_id: 1053`): **`Dye 9`** (`[a]c-[*]=&!@[*]-&!@C(=O)-&!@c[a]`)
  5. `MLSMR` priority 3 (`alert_id: 1029`): **`Ketone`** (`[#6]-C(=O)-[#6]`)

---

## 3. Verified Pharmacology, Reactivity & Series Analysis

### 3.1 Direct Bioactivity Data (`CHEMBL52708` / `CID 14459953`)
Only **1** bioactivity record exists in ChEMBL/PubChem (`AID 123048`), from Hulin et al. (*J. Med. Chem.* 1992, Document `CHEMBL1126043`, `PMID 1588563`, "Novel thiazolidine-2,4-diones as potent euglycemic agents"):
- **In vivo euglycemic activity (`CHEMBL375`, `C57/6J-ob/ob` mice, 10 mg/kg oral gavage):** `4.0%` blood glucose normalization (minimal in vivo euglycemic efficacy).
- **15-PGDH (`CHEMBL1293255`) experimental activity:** `0` records.
- **Safety / ADMET data:** `0` records for hERG, CYP450, GSH reactivity, or cytotoxicity.

### 3.2 Close Structural Cousins (>= 70% Tanimoto in ChEMBL)
- `CHEMBL53061` (`77.6%` similarity, from `CHEMBL1126043`, `PMID 1588563`): `99.0%`, `65.0%`, and `23.0%` blood glucose normalization in `ob/ob` mice across tested regimens.

### 3.3 Covalent Electrophile & TZD Class Liability
- **Reactive Enone Michael Acceptor:** The unhindered *(E)*-chalcone α,β-unsaturated ketone reacts covalently via 1,4-Michael addition with glutathione and protein cysteines, causing thiol depletion, covalent haptenation, false-positive assay interference (`Dye 9`), and antimitotic/cytotoxic liability shared across chalcones (cf. `CHEMBL60704`, `PMID 2362275`).
- **TZD Hepatotoxicity / Metabolic Class Risk:** The 2,4-thiazolidinedione moiety (`alert_id: 154`) carries well-established idiosyncratic hepatotoxicity (troglitazone-class oxidative ring cleavage) and fluid-retention liabilities unsuitable for chronic preventive administration.

---

## 4. 15-PGDH Pocket Engagement, Docking & MD Assessment
- **Docking (AutoDock Vina 1.2.7):** Consensus **`-10.632 kcal/mol`** (`conf1_kcal = -10.859 kcal/mol` on `9PFL`, `conf2_kcal = -10.405 kcal/mol` on `9PFM`; `Δ = 0.454 kcal/mol`), exceeding the 15-PGDH pearl cutoff (`-9.74 kcal/mol`; target `AUROC = 0.7679`, `EF10 = 1.97`).
- **Contacted Residues (`15` heavy-atom contacts, `2` polar):** `ALA140_A, GLN148_A, GLY184_A, ILE190_A, ILE194_A, LEU139_A, LEU191_A, NAD302_A, PHE185_A, SER138_A`. Contacts catalytic **Ser138**, cofactor **NAD302**, and **Gln148/Phe185**, omitting **Tyr151**.
- **Molecular Dynamics (37 °C OpenMM):** `STABLE_BINDER`, mean RMSD = **`1.522 Å`**, mean interaction energy = **`-31.64 kcal/mol`**.

---

## 5. Final Recommendation
**Do not advance (`REJECTED_CLINICAL_SAFETY`).** The unhindered chalcone Michael acceptor (`alert_id: 113, 1069`) paired with a TZD glitazone scaffold (`alert_id: 154`) constitutes a fatal reactive electrophile / PAINS liability for chronic 15-PGDH therapy.