# Scientific Audit Dossier: 15pgdh_CHEMBL36383 (`CHEMBL36383`)

**Target:** Human 15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (`15-PGDH`, gene `HPGD`, UniProt `P15428`, ChEMBL `CHEMBL1293255`)  
**Candidate:** `CHEMBL36383` | PubChem `CID 14913675` | Catalog (`max_phase = null`)  
**SMILES:** `Cc1oc(C2CCCCC2)nc1Cc1cc2cc(CC3OC(=O)NC3=O)ccc2o1`  
**InChIKey:** `NCAKHTZAZFEUOI-UHFFFAOYSA-N`  
**Verdict:** **UNCERTAIN_NEEDS_DATA**

---

## 1. Executive Summary
`CHEMBL36383` is a benzofuran-oxazolidinedione euglycemic agent (`C23H24N2O5`, `408.45 Da`) that scores `-10.585 kcal/mol` on 15-PGDH (`9PFL` `-10.783`, `9PFM` `-10.388`; `max_tanimoto = 0.2024`, `QED = 0.6657`) with `0` ChEMBL structural alerts and engages catalytic `SER138_A` alongside `NAD302_A` and `GLN148_A`. However, two major concerns limit immediate progression: (1) in 37 °C OpenMM MD it behaves as a **`MARGINAL_BINDER`** with elevated mean ligand RMSD (**`3.065 Å`**, interaction energy `-33.50 kcal/mol`); and (2) experimentally it exhibits potent *in vivo* hypoglycemic/insulin-sensitizing activity in diabetic mice (`91%` glucose normalization at `0.2 mg/kg` and `64%` at `0.1 mg/kg` vs. `50 mg/kg` ciglitazone, PMID `2033578`). Because this glitazone-like oxazolidinedione lacks *in vitro* PPAR-gamma `EC50`, human 15-PGDH `IC50`, and hERG/CYP safety data, it is classified as **UNCERTAIN_NEEDS_DATA**.

---

## 2. Physicochemical & Structural Profile
Verified from ChEMBL (`CHEMBL36383`):
- **Formula / MW:** `C23H24N2O5`, `408.45 Da`
- **Lipophilicity / Polarity:** `ALogP = 4.55`, `PSA = 94.57 Å²`
- **H-bond / Flexibility:** `HBD = 1`, `HBA = 6`, `Rotatable bonds = 5`, `Aromatic rings = 3`
- **Drug-likeness:** `0` Lipinski Ro5 violations, `QED = 0.6657` (ChEMBL `0.67`), `NP-likeness = 0.09`
- **Development Status:** Catalog compound (`max_phase = null`, `first_approval = null`, `withdrawn_flag = false`, `black_box_warning = 0`)
- **Structural Alerts:** `0` alerts in ChEMBL (`compound_structural_alert` empty).
- **PK / Tissue Distribution Note:** With `PSA = 94.57 Å²` and an acidic oxazolidinedione NH (`pKa ~6`), passive CNS penetration is expected to be low-to-moderate, favoring peripheral distribution.

---

## 3. Verified Pharmacology, Off-Target & Series Analysis

### 3.1 Direct Bioactivity Data (`CHEMBL36383` / `CID 14913675`)
Two ChEMBL records exist, both from Document `CHEMBL1125685` (*J. Med. Chem.* 1991, PMID `2033578`):
- **Mouse *in vivo* glucose normalization (`CHEMBL375`, `Mus musculus`):** `91.0%` glucose normalization at **`0.2 mg/kg`** (assay `CHEMBL722076`) and `64.0%` at **`0.1 mg/kg`** (assay `CHEMBL722075`), benchmarked against ciglitazone (`50 mg/kg`).
- **PubChem BioAssays:** `2` records under `CID 14913675` (matching the *J. Med. Chem.* 1991 assays).
- **15-PGDH (`CHEMBL1293255`) experimental data:** `0` records.

### 3.2 Close Structural Cousin (`>= 70%` Similarity in ChEMBL)
- **`CHEMBL338903` (`72.7%` similarity, `CHEMBL1129423`, PMID `8831756`):** Achieves `90–100%` glucose normalization in diabetic mice, confirming a potent *in vivo* euglycemic/PPAR-gamma-like oxazolidinedione scaffold.

### 3.3 Geriatric & Clinical Safety Considerations
Potent glitazone-like insulin sensitizers (`0.1–0.2 mg/kg` *in vivo* potency, ~250–500x ciglitazone) carry well-known geriatric class liabilities if mediated via PPAR-gamma agonism, including fluid retention, peripheral edema, heart failure exacerbation, and osteoporotic fracture risk. Direct *in vitro* PPAR-gamma/alpha/delta `EC50` and hERG/CYP data are currently absent.

---

## 4. 15-PGDH Pocket Engagement, Docking & MD Assessment
- **Docking (AutoDock Vina):** Consensus **`-10.585 kcal/mol`** (`9PFL`: `-10.783 kcal/mol`, `9PFM`: `-10.388 kcal/mol`), passing the `-9.74 kcal/mol` cutoff.
- **Contacted Residues (`14` contacts, `2` polar):** `ALA140_A, GLN148_A, GLY184_A, ILE190_A, LEU139_A, MET143_A, MET213_A, NAD302_A, PHE185_A, SER138_A` — notably engaging catalytic `SER138_A` and `NAD302_A`.
- **Molecular Dynamics (OpenMM, 37 °C):** **`MARGINAL_BINDER`**, mean RMSD **`3.065 Å`** (mean interaction energy `-33.50 kcal/mol`), signaling suboptimal binding-pose retention.

---

## 5. Recommended Next Experiments
1. **Human 15-PGDH enzymatic `IC50`** to verify direct inhibition vs. MD drift (`3.065 Å`).
2. **PPAR-gamma / PPAR-alpha / PPAR-delta transactivation `EC50`** counter-screen to quantify off-target insulin-sensitizer potency.
3. **hERG, CYP2C8/3A4, and hepatotoxicity** panel prior to any further medicinal chemistry.
