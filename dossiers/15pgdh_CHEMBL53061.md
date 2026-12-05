# Scientific Audit Dossier: 15pgdh_CHEMBL53061 (`CHEMBL53061`)

**Target:** Human 15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (`15-PGDH`, gene `HPGD`, UniProt `P15428`, ChEMBL `CHEMBL1293255`)  
**Candidate:** `CHEMBL53061` | PubChem `CID 14459942` | Catalog (`max_phase = null`)  
**SMILES:** `O=C1NC(=O)C(Cc2ccc(C(=O)/C=C/c3ccccc3)cc2)S1`  
**InChIKey:** `AVPFVBQJFBSPIS-DHZHZOJOSA-N`  
**Verdict:** **REJECTED_CLINICAL_SAFETY**

---

## 1. Executive Summary
`CHEMBL53061` is a 5-(4-cinnamoylbenzyl)-1,3-thiazolidine-2,4-dione (`C19H15NO3S`, `337.40 Da`), the unchlorinated parent analog of `CHEMBL52981`. Although it docks well into 15-PGDH (`-10.486 kcal/mol`; `9PFL` `-10.780`, `9PFM` `-10.193`; `STABLE_BINDER` MD `1.444 Å`) and contacts catalytic `SER138_A`, it fails safety screening due to **five ChEMBL structural alerts**—including `Dundee Michael acceptor` (`alert_id: 113`), `MLSMR vinyl michael acceptor1` (`alert_id: 1069`), `MLSMR Dye 9` (`alert_id: 1053` PAINS/chalcone), `Dundee thioester` (`alert_id: 154`), and `MLSMR Ketone` (`alert_id: 1029`)—coupled with strong *in vivo* oral TZD/euglycemic pharmacology in `ob/ob` mice (**`99.0%` glucose normalization at `25 mg/kg`**, `65.0%` at `10 mg/kg` PO, PMID `1588563`). Reactive electrophilic chalcone Michael acceptors with systemic glitazone activity are unsuitable for chronic anti-aging use.

---

## 2. Physicochemical & Structural Profile
Verified from ChEMBL (`CHEMBL53061`):
- **Formula / MW:** `C19H15NO3S`, `337.40 Da`
- **Lipophilicity / Polarity:** `ALogP = 3.48`, `PSA = 63.24 Å²`
- **H-bond / Flexibility:** `HBD = 1`, `HBA = 4`, `Rotatable bonds = 5`, `Aromatic rings = 2`
- **Drug-likeness:** `0` Lipinski Ro5 violations, `QED = 0.6701` (ChEMBL `0.67`), `NP-likeness = -0.01`
- **Development Status:** Catalog compound (`max_phase = null`, `first_approval = null`, `withdrawn_flag = false`, `black_box_warning = 0`)
- **Structural Alerts (`5` ChEMBL alerts):**
  1. `Dundee` **`Michael acceptor`** (`alert_id: 113`, priority `4`, SMARTS `C=!@CC=[O,S]`)
  2. `Dundee` **`thioester`** (`alert_id: 154`, priority `4`, SMARTS `SC=O`)
  3. `MLSMR` **`vinyl michael acceptor1`** (`alert_id: 1069`, priority `3`, SMARTS `[#6]-[CH1]=C-C(=O)[#6,#7,#8]`)
  4. `MLSMR` **`Dye 9`** (`alert_id: 1053`, priority `3`, SMARTS `[a]c-[*]=&!@[*]-&!@C(=O)-&!@c[a]`)
  5. `MLSMR` **`Ketone`** (`alert_id: 1029`, priority `3`, SMARTS `[#6]-C(=O)-[#6]`)

---

## 3. Verified Pharmacology, Off-Target & Series Analysis

### 3.1 Direct Bioactivity Data (`CHEMBL53061` / `CID 14459942`)
Three ChEMBL bioactivity records exist from Document `CHEMBL1126043` (*J. Med. Chem.* 1992, PMID `1588563`):
- **C57/6J-ob/ob mouse oral euglycemic assay (`CHEMBL375`, `Mus musculus`):** **`99.0%`** blood glucose normalization at `25 mg/kg` PO (assay `CHEMBL725567`), **`65.0%`** at `10 mg/kg` PO (assay `CHEMBL726913`), and **`23.0%`** at `5 mg/kg` PO (assay `CHEMBL725568`).
- **PubChem BioAssays:** `3` records under `CID 14459942` (corresponding to the *J. Med. Chem.* 1992 assays).
- **15-PGDH (`CHEMBL1293255`) experimental data:** `0` records.

### 3.2 Close Structural Cousins (`>= 70%` Similarity in ChEMBL)
Eight close cousins appear in ChEMBL (`>= 74%` similarity), primarily from `CHEMBL1126043` (PMID `1588563`), including `CHEMBL291464` (87.0% sim, `65%`/`56%` normalization), `CHEMBL53006` (76.9% sim, `96%`/`64%`/`57%` normalization), `CHEMBL55417` (74.0% sim, `68%`), and Wave 1 reject `CHEMBL52708` (77.6% sim). Additionally, `CHEMBL599271` (74.4% sim, `CHEMBL1156842`, PMID `20064714`) is a **`2,094 nM` FFAR1/GPR40 agonist**.

### 3.3 Safety & Reactivity Assessment
The chalcone enone (`C=C-C(=O)`) drives thiol-conjugating Michael reactivity (`113`, `1069`) and PAINS `Dye 9` interference (`1053`), while the TZD core (`154`) confers potent systemic oral hypoglycemic/glitazone activity (`99%` normalization at `25 mg/kg` PO). Unacceptable for chronic geroprotective repurposing.

---

## 4. 15-PGDH Pocket Engagement, Docking & MD Assessment
- **Docking (AutoDock Vina):** Consensus **`-10.486 kcal/mol`** (`9PFL`: `-10.780 kcal/mol`, `9PFM`: `-10.193 kcal/mol`), passing the `-9.74 kcal/mol` cutoff.
- **Contacted Residues (`15` contacts, `2` polar):** `ALA140_A, ASN95_A, GLN148_A, GLY184_A, ILE190_A, ILE194_A, LEU139_A, NAD302_A, PHE185_A, SER138_A`.
- **Molecular Dynamics (OpenMM, 37 °C):** `STABLE_BINDER`, mean RMSD `1.444 Å`, mean interaction energy `-28.52 kcal/mol`.

---

## 5. Verdict Justification
**`REJECTED_CLINICAL_SAFETY`**: Carries 5 ChEMBL structural alerts (reactive chalcone `Michael acceptor` `113`/`1069`, `Dye 9` PAINS `1053`, `thioester` `154`, `Ketone` `1029`) and potent oral *in vivo* euglycemic TZD pharmacology (`99%` at `25 mg/kg` PO, PMID `1588563`).
