# Scientific Audit Dossier: 15pgdh_CHEMBL51813 (CHEMBL51813)

**Target:** Human 15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (`15-PGDH`, gene `HPGD`, UniProt `P15428`, ChEMBL `CHEMBL1293255`)  
**Candidate:** `CHEMBL51813` | PubChem `CID 14459948`  
**Chemical Class:** Cinnamoyl-chalcone / 2,4-thiazolidinedione (TZD) hybrid (`5-[4-[(E)-3-(2-methylphenyl)prop-2-enoyl]benzyl]-1,3-thiazolidine-2,4-dione`)  
**Canonical SMILES:** `Cc1ccccc1/C=C/C(=O)c1ccc(CC2SC(=O)NC2=O)cc1`  
**InChIKey:** `IHRPYRQPHZUSSW-ZHACJKMWSA-N`  
**Verdict:** **REJECTED_CLINICAL_SAFETY**

---

## 1. Executive Summary
`CHEMBL51813` scores well in 15-PGDH computational docking (consensus **-10.808 kcal/mol**, beating the `-9.74 kcal/mol` pearl cutoff; 37 °C OpenMM MD **STABLE_BINDER**, mean RMSD **1.244 Å**, interaction energy **-26.13 kcal/mol**) with low similarity to known 15-PGDH actives (`max_tanimoto = 0.2143`). However, the molecule combines an **unhindered α,β-unsaturated chalcone Michael acceptor** (`C=CC(=O)`, triggering **Dundee priority-4 `Michael acceptor` (`alert_id: 113`)**, **MLSMR `vinyl michael acceptor1` (`1069`)**, and **`Dye 9` (`1053`)**) with a **thiazolidine-2,4-dione (TZD) euglycemic/glitazone pharmacophore** (`Dundee thioester alert_id: 154`), tested only for in vivo glucose lowering in `ob/ob` mice (`21%` normalization at `10 mg/kg`, Hulin et al., *J. Med. Chem.* 1992, `PMID 1588563`). Because an unhindered enone Michael acceptor poses a **fatal covalent/thiol-reactive PAINS-class liability** (alongside TZD metabolic/DILI class risk) unsuitable for chronic geroprotective 15-PGDH inhibition, **REJECTED_CLINICAL_SAFETY** is assigned.

---

## 2. Physicochemical & Structural Profile
Verified from ChEMBL (`CHEMBL51813`):
- **Formula / MW:** `C20H17NO3S`, `351.43 Da`
- **Lipophilicity / Polarity:** `alogp = 3.79`, `TPSA = 63.24 Å²`
- **H-bond / Flexibility:** `HBD = 1`, `HBA = 4`, `Rotatable bonds = 5`, `Aromatic rings = 2`
- **Drug-likeness:** `0` Lipinski Ro5 violations, `QED = 0.6576` (ChEMBL `0.66`), `NP-likeness = -0.25`
- **Development Status:** Preclinical catalog compound (`max_phase = null`, `withdrawn_flag = false`, `black_box_warning = 0`)
- **Structural Alerts (5 ChEMBL alerts):**
  1. `Dundee` priority 4 (`alert_id: 113`): **`Michael acceptor`** (`C=!@CC=[O,S]`)
  2. `Dundee` priority 4 (`alert_id: 154`): **`thioester`** (`SC=O`, on the 2,4-thiazolidinedione ring)
  3. `MLSMR` priority 3 (`alert_id: 1069`): **`vinyl michael acceptor1`** (`[#6]-[CH1]=C-C(=O)[#6,#7,#8]`)
  4. `MLSMR` priority 3 (`alert_id: 1053`): **`Dye 9`** (`[a]c-[*]=&!@[*]-&!@C(=O)-&!@c[a]`)
  5. `MLSMR` priority 3 (`alert_id: 1029`): **`Ketone`** (`[#6]-C(=O)-[#6]`)

---

## 3. Verified Pharmacology, Reactivity & Series Analysis

### 3.1 Direct Bioactivity Data (`CHEMBL51813` / `CID 14459948`)
Only **1** bioactivity record exists in ChEMBL/PubChem (`AID 123048`), from Hulin et al. (*J. Med. Chem.* 1992, Document `CHEMBL1126043`, `PMID 1588563`, "Novel thiazolidine-2,4-diones as potent euglycemic agents"):
- **In vivo euglycemic activity (`CHEMBL375`, `C57/6J-ob/ob` mice, 10 mg/kg oral gavage):** `21.0%` blood glucose normalization.
- **15-PGDH (`CHEMBL1293255`) experimental activity:** `0` records.
- **Safety / ADMET data:** `0` records for hERG, CYP450, GSH reactivity, PPARγ activation, or cytotoxicity.

### 3.2 Close Structural Cousins (>= 70% Tanimoto in ChEMBL)
All 6 ChEMBL cousins (`72.0–78.0%` similarity) belong to the same 1992 TZD euglycemic series (`CHEMBL1126043`, `PMID 1588563`):
- `CHEMBL53061` (`72.0%` sim): `99.0%` blood glucose normalization in `ob/ob` mice.
- `CHEMBL294701` (`75.5%` sim): `66.0%` / `50.0%` blood glucose normalization.
- `CHEMBL52981` (`76.5%` sim): `65.0%` / `44.0%` blood glucose normalization.
- `CHEMBL54757` (`75.5%` sim): `56.0%` blood glucose normalization.

### 3.3 Reactive Electrophile & Clinical Safety Liability
- **Unhindered Chalcone Michael Acceptor:** The *(E)*-enone bridge (`Ar-CH=CH-C(=O)-Ar'`) is a classic soft electrophile that undergoes irreversible 1,4-conjugate addition with cellular thiols (glutathione, protein cysteines) and triggers nonspecific assay interference (`Dye 9` / `Michael acceptor`), oxidative stress, and potential antimitotic tubulin/electrophile toxicity (cf. structurally related chalcone `CHEMBL60704`, antimitotic in HeLa cells, `PMID 2362275`).
- **TZD Scaffold Liability:** The 2,4-thiazolidinedione headgroup confers potential PPARγ/mitochondrial off-target pharmacology (fluid retention, weight gain, bone loss, and troglitazone-like DILI risk via S-oxidation/ring opening).

---

## 4. 15-PGDH Pocket Engagement, Docking & MD Assessment
- **Docking (AutoDock Vina 1.2.7):** Consensus **`-10.808 kcal/mol`** (`conf1_kcal = -11.186 kcal/mol` on `9PFL`, `conf2_kcal = -10.43 kcal/mol` on `9PFM`; `Δ = 0.756 kcal/mol`), beating the 15-PGDH pearl cutoff (`-9.74 kcal/mol`; target `AUROC = 0.7679`, `EF10 = 1.97`).
- **Contacted Residues (`14` heavy-atom contacts, `2` polar):** `ALA140_A, ASN95_A, GLN148_A, GLY184_A, ILE190_A, ILE194_A, LEU139_A, NAD302_A, PHE185_A, SER138_A`. Contacts catalytic **Ser138** and cofactor **NAD302**, plus **Gln148/Phe185/Ile190/Ile194** (missing **Tyr151**).
- **Molecular Dynamics (37 °C OpenMM):** `STABLE_BINDER`, mean RMSD = **`1.244 Å`**, mean interaction energy = **`-26.13 kcal/mol`**.

---

## 5. Final Recommendation
**Do not advance (`REJECTED_CLINICAL_SAFETY`).** The combination of an unhindered covalent chalcone Michael acceptor (`alert_id: 113, 1069`) and a TZD glitazone scaffold (`alert_id: 154`) creates unacceptable electrophilic/PAINS and hepatotoxic risks for chronic aging therapy; only a saturated-ketone/enone-free analog could be reconsidered.