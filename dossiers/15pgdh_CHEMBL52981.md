# Scientific Audit Dossier: 15pgdh_CHEMBL52981 (`CHEMBL52981`)

**Target:** Human 15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (`15-PGDH`, gene `HPGD`, UniProt `P15428`, ChEMBL `CHEMBL1293255`)  
**Candidate:** `CHEMBL52981` | PubChem `CID 14459944` | Catalog (`max_phase = null`)  
**SMILES:** `O=C1NC(=O)C(Cc2ccc(C(=O)/C=C/c3ccccc3Cl)cc2)S1`  
**InChIKey:** `GHUKUUKWEDCSEA-MDZDMXLPSA-N`  
**Verdict:** **REJECTED_CLINICAL_SAFETY**

---

## 1. Executive Summary
`CHEMBL52981` is a 5-[4-(2-chlorocinnamoyl)benzyl]-1,3-thiazolidine-2,4-dione (`C19H14ClNO3S`, `371.85 Da`), combining a thiazolidinedione (TZD) headgroup with a reactive alpha,beta-unsaturated **chalcone** linker. Although it scores `-10.562 kcal/mol` by Vina docking (`9PFL` `-11.025`, `9PFM` `-10.098`) and `STABLE_BINDER` in MD (`1.321 Å`), it triggers **five ChEMBL structural alerts**—including `Dundee Michael acceptor` (`alert_id: 113`), `MLSMR vinyl michael acceptor1` (`alert_id: 1069`), `MLSMR Dye 9` (`alert_id: 1053` PAINS/chalcone motif), `Dundee thioester` (`alert_id: 154`), and `MLSMR Ketone` (`alert_id: 1029`)—and shows potent *in vivo* oral TZD/euglycemic activity in `ob/ob` mice (`65%` glucose normalization at `5 mg/kg` PO, PMID `1588563`). Electrophilic chalcone Michael acceptors combined with systemic glitazone pharmacology pose unacceptable covalent reactivity, assay-interference, and geriatric safety risks.

---

## 2. Physicochemical & Structural Profile
Verified from ChEMBL (`CHEMBL52981`):
- **Formula / MW:** `C19H14ClNO3S`, `371.85 Da`
- **Lipophilicity / Polarity:** `ALogP = 4.13`, `PSA = 63.24 Å²`
- **H-bond / Flexibility:** `HBD = 1`, `HBA = 4`, `Rotatable bonds = 5`, `Aromatic rings = 2`
- **Drug-likeness:** `0` Lipinski Ro5 violations, `QED = 0.6337` (ChEMBL `0.63`), `NP-likeness = -0.47`
- **Development Status:** Catalog compound (`max_phase = null`, `first_approval = null`, `withdrawn_flag = false`, `black_box_warning = 0`)
- **Structural Alerts (`5` ChEMBL alerts):**
  1. `Dundee` **`Michael acceptor`** (`alert_id: 113`, priority `4`, SMARTS `C=!@CC=[O,S]`)
  2. `Dundee` **`thioester`** (`alert_id: 154`, priority `4`, SMARTS `SC=O`)
  3. `MLSMR` **`vinyl michael acceptor1`** (`alert_id: 1069`, priority `3`, SMARTS `[#6]-[CH1]=C-C(=O)[#6,#7,#8]`)
  4. `MLSMR` **`Dye 9`** (`alert_id: 1053`, priority `3`, SMARTS `[a]c-[*]=&!@[*]-&!@C(=O)-&!@c[a]`)
  5. `MLSMR` **`Ketone`** (`alert_id: 1029`, priority `3`, SMARTS `[#6]-C(=O)-[#6]`)

---

## 3. Verified Pharmacology, Off-Target & Series Analysis

### 3.1 Direct Bioactivity Data (`CHEMBL52981` / `CID 14459944`)
Two ChEMBL bioactivity records exist from Document `CHEMBL1126043` (*J. Med. Chem.* 1992, PMID `1588563`):
- **C57/6J-ob/ob mouse oral euglycemic assay (`CHEMBL375`, `Mus musculus`):** `65.0%` blood glucose normalization at **`5 mg/kg`** PO (assay `CHEMBL725568`) and `44.0%` at **`10 mg/kg`** PO (assay `CHEMBL726913`).
- **PubChem BioAssays:** `2` records under `CID 14459944` (matching the *J. Med. Chem.* 1992 mouse studies).
- **15-PGDH (`CHEMBL1293255`) experimental data:** `0` records.

### 3.2 Close Structural Cousins (`>= 70%` Similarity in ChEMBL)
Six structural cousins from `CHEMBL1126043` (PMID `1588563`) all belong to the same chalcone-TZD oral hypoglycemic series:
- `CHEMBL53061` (72.0% sim, unsubstituted phenyl chalcone): `99%`, `65%`, `23%` mouse glucose normalization.
- `CHEMBL294701` (72.2% sim): `66%` and `50%` normalization.
- `CHEMBL300133` (72.2% sim): `57%` and `39%` normalization.
- `CHEMBL54757` (72.2% sim): `56%` normalization.
- `CHEMBL51813` (76.5% sim, previously audited in Wave 1 as `REJECTED_CLINICAL_SAFETY`): `21%` normalization.

### 3.3 Safety & Reactivity Assessment
The conjugated enone (`C=C-C(=O)`) is a classic thiol-reactive Michael acceptor (`alert_id: 113`, `1069`) and PAINS/chromophoric `Dye 9` motif (`alert_id: 1053`) prone to nonspecific glutathione depletion, covalent protein adduct formation, and redox/assay interference. Combined with the TZD moiety (`alert_id: 154`) and potent *in vivo* oral hypoglycemic activity (`5 mg/kg` PO), chronic geroprotective use is unsafe.

---

## 4. 15-PGDH Pocket Engagement, Docking & MD Assessment
- **Docking (AutoDock Vina):** Consensus **`-10.562 kcal/mol`** (`9PFL`: `-11.025 kcal/mol`, `9PFM`: `-10.098 kcal/mol`), passing the `-9.74 kcal/mol` cutoff.
- **Contacted Residues (`15` contacts, `1` polar):** `ALA140_A, ASN95_A, GLN148_A, GLY184_A, ILE190_A, ILE194_A, LEU139_A, MET143_A, NAD302_A, PHE185_A`.
- **Molecular Dynamics (OpenMM, 37 °C):** `STABLE_BINDER`, mean RMSD `1.321 Å`, mean interaction energy `-25.68 kcal/mol`.

---

## 5. Verdict Justification
**`REJECTED_CLINICAL_SAFETY`**: Five ChEMBL structural alerts including reactive chalcone `Michael acceptor` (`113`), `vinyl michael acceptor1` (`1069`), `Dye 9` PAINS (`1053`), and `thioester` (`154`), paired with potent oral *in vivo* TZD hypoglycemic activity (`65%` normalization at `5 mg/kg` PO, PMID `1588563`).
