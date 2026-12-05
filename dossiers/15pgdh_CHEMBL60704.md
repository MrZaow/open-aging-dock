# Scientific Audit Dossier: 15pgdh_CHEMBL60704 (CHEMBL60704)

**Target:** Human 15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (`15-PGDH`, gene `HPGD`, UniProt `P15428`, ChEMBL `CHEMBL1293255`)  
**Candidate:** `CHEMBL60704` | PubChem `CID 6053927`  
**Chemical Class:** *N*-acetylamino-trifluoromethyl-chalcone (`N-[4-[(E)-3-oxo-3-[3-(trifluoromethyl)phenyl]prop-1-enyl]phenyl]acetamide`)  
**Canonical SMILES:** `CC(=O)Nc1ccc(/C=C/C(=O)c2cccc(C(F)(F)F)c2)cc1`  
**InChIKey:** `UUPWAXWVVQLXTB-JXMROGBWSA-N`  
**Verdict:** **REJECTED_CLINICAL_SAFETY**

---

## 1. Executive Summary
`CHEMBL60704` achieves a favorable computational 15-PGDH docking score (consensus **-10.77 kcal/mol**, exceeding the `-9.74 kcal/mol` pearl cutoff; 37 °C OpenMM MD **STABLE_BINDER**, mean RMSD **2.325 Å**, interaction energy **-30.94 kcal/mol**) with low 2D similarity to known 15-PGDH actives (`max_tanimoto = 0.2535`). However, `CHEMBL60704` is a **published antimitotic chalcone** (`ED = 25.0 µg/mL` in HeLa cells after 6 h exposure, Edwards et al., *J. Med. Chem.* 1990, `PMID 2362275`) carrying an **unhindered α,β-unsaturated ketone Michael acceptor** (`Dundee alert_id: 113`, `MLSMR alert_id: 1069`, `Dye 9 alert_id: 1053`). Both its **verified antimitotic mechanism** and **reactive Michael acceptor liability** strictly disqualify it from chronic geroprotective 15-PGDH development (**REJECTED_CLINICAL_SAFETY**).

---

## 2. Physicochemical & Structural Profile
Verified from ChEMBL (`CHEMBL60704`):
- **Formula / MW:** `C18H14F3NO2`, `333.31 Da`
- **Lipophilicity / Polarity:** `alogp = 4.56`, `TPSA = 46.17 Å²`
- **H-bond / Flexibility:** `HBD = 1`, `HBA = 2`, `Rotatable bonds = 4`, `Aromatic rings = 2`
- **Drug-likeness:** `0` Lipinski Ro5 violations, `QED = 0.6584` (ChEMBL `0.66`), `NP-likeness = -1.02`
- **Development Status:** Preclinical catalog compound (`max_phase = null`, `withdrawn_flag = false`, `black_box_warning = 0`)
- **Structural Alerts (4 ChEMBL alerts):**
  1. `Dundee` priority 4 (`alert_id: 113`): **`Michael acceptor`** (`C=!@CC=[O,S]`)
  2. `MLSMR` priority 3 (`alert_id: 1069`): **`vinyl michael acceptor1`** (`[#6]-[CH1]=C-C(=O)[#6,#7,#8]`)
  3. `MLSMR` priority 3 (`alert_id: 1053`): **`Dye 9`** (`[a]c-[*]=&!@[*]-&!@C(=O)-&!@c[a]`)
  4. `MLSMR` priority 3 (`alert_id: 1029`): **`Ketone`** (`[#6]-C(=O)-[#6]`)

---

## 3. Verified Pharmacology, Antimitotic Mechanism & Reactivity

### 3.1 Direct Bioactivity Data (`CHEMBL60704` / `CID 6053927`)
The sole verified ChEMBL/PubChem bioactivity record (`AID 86838`) is from Edwards et al. (*J. Med. Chem.* 1990, Document `CHEMBL1124841`, `PMID 2362275`, "Chalcones: a new class of antimitotic agents"):
- **HeLa cells (`CHEMBL399`, in vitro antimitotic activity, 6 h exposure):** `ED = 25.0 µg/mL` (`~75 µM`).
- **Close ChEMBL structural cousins (`>= 70%` Tanimoto):** `0` hits returned.
- **15-PGDH (`CHEMBL1293255`) experimental activity:** `0` records.
- **Safety / ADMET data:** `0` records for hERG, CYP450, Ames, or in vivo tolerability.

### 3.2 Mechanistic & Safety Disqualification
- **Antimitotic / Cytotoxic Class Liability:** Edwards et al. (`PMID 2362275`) explicitly characterized this chalcone series as **antimitotic agents** disrupting mitotic spindle assembly / cell division (colchicine-site tubulin perturbation and electrophilic thiol reactivity). Chronic administration of an antimitotic compound is contraindicated for tissue regeneration and healthy aging (myelosuppression, teratogenicity, mucosal toxicity, and stem-cell arrest—directly counteracting 15-PGDH inhibition's pro-regenerative goal).
- **Reactive Michael Acceptor (`alert_id: 113, 1069`):** The unhindered chalcone enone undergoes non-selective 1,4-conjugate addition with nucleophilic cysteines and glutathione, generating covalent off-target adducts, assay interference (`Dye 9`), and metabolic aniline/enone toxicity (plus potential deacetylation to a mutagenic aromatic amine).

---

## 4. 15-PGDH Pocket Engagement, Docking & MD Assessment
- **Docking (AutoDock Vina 1.2.7):** Consensus **`-10.77 kcal/mol`** (`conf1_kcal = -11.139 kcal/mol` on `9PFL`, `conf2_kcal = -10.401 kcal/mol` on `9PFM`; `Δ = 0.738 kcal/mol`), exceeding the 15-PGDH pearl cutoff (`-9.74 kcal/mol`; target `AUROC = 0.7679`, `EF10 = 1.97`).
- **Contacted Residues (`14` heavy-atom contacts, `4` polar):** `ALA140_A, GLN148_A, GLY184_A, ILE190_A, LEU139_A, LEU191_A, MET143_A, NAD302_A, PHE185_A, PRO183_A`. Engages the hydrophobic substrate channel (`Leu139`, `Ala140`, `Met143`, `Phe185`, `Ile190`, `Leu191`) and cofactor `NAD302_A`, but omits catalytic **Ser138** and **Tyr151**.
- **Molecular Dynamics (37 °C OpenMM):** `STABLE_BINDER`, mean RMSD = **`2.325 Å`**, mean interaction energy = **`-30.94 kcal/mol`**.

---

## 5. Final Recommendation
**Do not advance (`REJECTED_CLINICAL_SAFETY`).** Verified antimitotic activity in HeLa cells (`ED = 25 µg/mL`, `PMID 2362275`) combined with an unhindered reactive chalcone Michael acceptor (`alert_id: 113, 1069`) renders `CHEMBL60704` unsafe for geroprotective 15-PGDH development.