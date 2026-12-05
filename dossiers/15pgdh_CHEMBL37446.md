# Scientific Audit Dossier: 15pgdh_CHEMBL37446 (`CHEMBL37446`)

**Target:** Human 15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (`15-PGDH`, gene `HPGD`, UniProt `P15428`, ChEMBL `CHEMBL1293255`)  
**Candidate:** `CHEMBL37446` | PubChem `CID 10521843` | Catalog (`max_phase = null`)  
**SMILES:** `CC1CCC(C)N1CCCNC(=O)C(c1ccccc1)c1ccccc1`  
**InChIKey:** `QTFOYIFTXHRBDC-UHFFFAOYSA-N`  
**Verdict:** **UNCERTAIN_NEEDS_DATA**

---

## 1. Executive Summary
`CHEMBL37446` is `N-[3-(2,5-dimethylpyrrolidin-1-yl)propyl]-2,2-diphenylacetamide` (`C23H30N2O`, `350.51 Da`), demonstrating strong 15-PGDH docking (`-10.373 kcal/mol`; `9PFL` `-9.952`, `9PFM` `-10.795`), **`STABLE_BINDER`** 37 °C MD (`2.226 Å`, strong interaction energy **`-47.25 kcal/mol`**), and `QED = 0.7593`. Experimentally, it inhibits rat brain voltage-gated sodium channel `NaV1.2` (`CHEMBL3399`, `IC50 = 4,600 nM`, PMID `8691482`). However, close structural analogs in the same Class I antiarrhythmic/local-anesthetic series hit brain `Na⁺` channels at **`Ki = 64.0 nM`** (`CHEMBL92977`) and an unmapped target at **`IC50 = 46.0 nM`** (`CHEMBL282833`, `90.2%` sim). Combined with `3` structural alerts (`Aliphatic long chain 63/1040`, `MLSMR Dye 11 1052`), low `PSA = 32.34 Å²`, `ALogP = 4.20`, and a basic tertiary amine (classic CNS + hERG/NaV1.5 cardiotoxicity pharmacophore), **UNCERTAIN_NEEDS_DATA** is assigned pending 15-PGDH and cardiac ion-channel profiling.

---

## 2. Physicochemical & Structural Profile
Verified from ChEMBL (`CHEMBL37446`):
- **Formula / MW:** `C23H30N2O`, `350.51 Da`
- **Lipophilicity / Polarity:** `ALogP = 4.20`, **`PSA = 32.34 Å²`**
- **H-bond / Flexibility:** `HBD = 1`, `HBA = 2`, `Rotatable bonds = 7`, `Aromatic rings = 2`
- **Drug-likeness:** `0` Lipinski Ro5 violations, `QED = 0.7593` (ChEMBL `0.76`), `NP-likeness = -0.82`
- **Development Status:** Catalog compound (`max_phase = null`, `first_approval = null`, `withdrawn_flag = false`, `black_box_warning = 0`)
- **Structural Alerts (`3` ChEMBL alerts):**
  1. `Dundee` **`Aliphatic long chain`** (`alert_id: 63`, priority `4`)
  2. `MLSMR` **`Long aliphatic chain`** (`alert_id: 1040`, priority `3`) — flexible propyl-pyrrolidine linker.
  3. `MLSMR` **`Dye 11`** (`alert_id: 1052`, priority `3`, SMARTS `*=,:[#6]C([#6]=,:*)[#6]=,:*`) — diphenylacetyl (`Ar2CH-C(=O)`) motif.

---

## 3. Verified Pharmacology, Off-Target & Series Analysis

### 3.1 Direct Bioactivity Data (`CHEMBL37446` / `CID 10521843`)
- **Rat Sodium Channel Type 2 Alpha (`NaV1.2`, `CHEMBL3399`, `Rattus norvegicus`):** **`IC50 = 4,600 nM`** (`4.6 uM`, `pChEMBL = 5.34`, CHO cells, Document `CHEMBL1129544`, PMID `8691482`, *J. Med. Chem.* 1996, PubChem `AID 215805`).
- **15-PGDH (`CHEMBL1293255`) experimental data:** `0` records.

### 3.2 Close Structural Cousins (`>= 70%` Similarity in ChEMBL)
Five close analogs from the same sodium-channel / antiarrhythmic program (`PMID 8295214`, `8691482`, `11170622`) exhibit potent sub-micromolar ion-channel activity:
- **`CHEMBL282833` (`90.2%` sim):** Brain `Na⁺` channel (`CHEMBL2095171`) `Ki = 260 nM`, `NaV1.2 IC50 = 2,700 nM`, rat `IC50 = 5,000 nM`, and `CHEMBL612545 IC50 = 46.0 nM` (`PMID 11170622`).
- **`CHEMBL92977` (`70.2%` sim):** Brain `Na⁺` channel **`Ki = 64.0 nM`**, `NaV1.2 IC50 = 5,700 nM`.
- **`CHEMBL327859` (`70.2%` sim):** Brain `Na⁺` channel `Ki = 110 nM`; **`CHEMBL92071` (`70.2%` sim):** `Ki = 130 nM`.

### 3.3 Safety & CNS/Cardiac Risk
Basic tertiary amines bearing lipophilic diphenylacetyl groups (`PSA = 32.34 Å²`, `ALogP = 4.20`) readily cross the BBB and carry high risk of cardiac `hERG` / `NaV1.5` blockade (QRS/QT prolongation, arrhythmia in geriatric patients) and muscarinic/CNS anticholinergic effects.

---

## 4. 15-PGDH Pocket Engagement, Docking & MD Assessment
- **Docking (AutoDock Vina):** Consensus **`-10.373 kcal/mol`** (`9PFL`: `-9.952 kcal/mol`, `9PFM`: `-10.795 kcal/mol`), passing the `-9.74 kcal/mol` cutoff.
- **Contacted Residues (`17` contacts, `1` polar):** `ALA140_A, ASN95_A, GLN148_A, GLY184_A, ILE190_A, ILE194_A, ILE210_A, LEU139_A, LEU191_A, MET143_A`.
- **Molecular Dynamics (OpenMM, 37 °C):** **`STABLE_BINDER`**, mean RMSD `2.226 Å`, strong interaction energy **`-47.25 kcal/mol`**.

---

## 5. Recommended Next Experiments
1. **Human 15-PGDH enzymatic `IC50`** to verify target inhibition.
2. **Cardiac `hERG` and `NaV1.5` patch-clamp `IC50`** plus **`NaV1.2` / muscarinic M1-M3** counter-screens.
3. **Peripheralization SAR** (quaternization or `-COOH` introduction) if 15-PGDH potency is confirmed, to eliminate CNS and cardiac ion-channel liabilities.
