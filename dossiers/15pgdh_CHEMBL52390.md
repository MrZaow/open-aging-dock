# Scientific Audit Dossier: 15pgdh_CHEMBL52390 (`CHEMBL52390`)

**Target:** Human 15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (`15-PGDH`, gene `HPGD`, UniProt `P15428`, ChEMBL `CHEMBL1293255`)  
**Candidate:** `CHEMBL52390` | PubChem `CID 10904155` | Catalog (`max_phase = null`)  
**SMILES:** `O=C1NC(Cc2c[nH]c3ccccc23)C(=O)N1CCCc1ccccc1`  
**InChIKey:** `CYUSVHNZKWRSMW-UHFFFAOYSA-N`  
**Verdict:** **UNCERTAIN_NEEDS_DATA**

---

## 1. Executive Summary
`CHEMBL52390` is a tryptophan-derived hydantoin (`5-((1H-indol-3-yl)methyl)-3-(3-phenylpropyl)imidazolidine-2,4-dione`, `C21H21N3O2`, `347.42 Da`) showing solid 15-PGDH computational engagement: consensus Vina **`-10.367 kcal/mol`** (`9PFL` `-10.682`, `9PFM` `-10.053`), **`16` contacts with `3` polar contacts**, **`STABLE_BINDER`** in 37 °C OpenMM MD (tight mean RMSD **`1.288 Å`**, interaction energy **`-34.14 kcal/mol`**), `0` Ro5 violations, and `QED = 0.6723`. Experimentally, it shows weak human cannabinoid `CB1` receptor displacement (`44.3%` at `10 uM`, PMID `11960486`) with zero `< 100 nM` off-targets in ChEMBL or its `>=72%` analogs (`CB1 28.8–64%` at `10 uM`; `MLL1 3.16 uM`). It carries one Dundee structural alert (`hydantoin`, `alert_id: 102`, priority 4) and lacks experimental 15-PGDH, COX-1/2, hERG, and CYP data, placing it in **UNCERTAIN_NEEDS_DATA**.

---

## 2. Physicochemical & Structural Profile
Verified from ChEMBL (`CHEMBL52390`):
- **Formula / MW:** `C21H21N3O2`, `347.42 Da`
- **Lipophilicity / Polarity:** `ALogP = 3.26`, `PSA = 65.20 Å²`
- **H-bond / Flexibility:** `HBD = 2`, `HBA = 2`, `Rotatable bonds = 6`, `Aromatic rings = 3`
- **Drug-likeness:** `0` Lipinski Ro5 violations, `QED = 0.6723` (ChEMBL `0.67`), `NP-likeness = -0.37`
- **Development Status:** Catalog compound (`max_phase = null`, `first_approval = null`, `withdrawn_flag = false`, `black_box_warning = 0`)
- **Structural Alerts (`1` ChEMBL alert):**
  1. `Dundee` **`hydantoin`** (`alert_id: 102`, priority `4`, SMARTS `C1NC(=O)NC(=O)1`) — common pharmacophoric heterocycle (present in approved drugs such as phenytoin/enzalutamide, not a Michael electrophile, though requiring metabolic/CYP profiling).

---

## 3. Verified Pharmacology, Off-Target & Series Analysis

### 3.1 Direct Bioactivity Data (`CHEMBL52390` / `CID 10904155`)
Two ChEMBL records exist from Document `CHEMBL1135925` (*J. Med. Chem.* 2002, PMID `11960486`):
- **Human Cannabinoid Receptor 1 (`CB1`, `CHEMBL218`, `Homo sapiens`):** `44.3%` displacement of `[3H]-SR-141716A` at **`10 uM`** (`IC50 > 10,000 nM`, CHO cells, assay `CHEMBL658111` / PubChem `AID 49328`).
- **Lipophilicity (`CHEMBL2362975`):** RP-HPLC `CLIP = 2.8` (assay `CHEMBL644890`).
- **15-PGDH (`CHEMBL1293255`) experimental data:** `0` records.

### 3.2 Close Structural Cousins (`>= 70%` Similarity in ChEMBL)
- **`CHEMBL49020` (`87.0%` sim, PMID `11960486`):** Human CB1 `64.0%` displacement at `10 uM`.
- **`CHEMBL433462` (`75.5%` sim, PMID `11960486`):** Human CB1 `< 5.0%` displacement at `10 uM`.
- **`CHEMBL46549` (`72.5%` sim, PMID `11960486`):** Human CB1 `28.8%` displacement at `10 uM`.
- **`CHEMBL1377843` (`75.0%` sim, `CHEMBL1201862`):** `KMT2A/MLL1 = 3,162.3 nM`, `P. falciparum = 827.5 nM`, `GNAS = 22,387 nM`.
No sub-100 nM off-targets appear across `CHEMBL52390` or its cousins.

---

## 4. 15-PGDH Pocket Engagement, Docking & MD Assessment
- **Docking (AutoDock Vina):** Consensus **`-10.367 kcal/mol`** (`9PFL`: `-10.682 kcal/mol`, `9PFM`: `-10.053 kcal/mol`), passing the `-9.74 kcal/mol` cutoff.
- **Contacted Residues (`16` contacts, `3` polar):** `ALA140_A, ASN95_A, GLN148_A, GLY184_A, ILE190_A, ILE194_A, LEU139_A, LEU191_A, MET143_A, NAD302_A`.
- **Molecular Dynamics (OpenMM, 37 °C):** **`STABLE_BINDER`**, tight mean RMSD **`1.288 Å`**, mean interaction energy **`-34.14 kcal/mol`**.

---

## 5. Recommended Next Experiments
1. **Human 15-PGDH enzymatic `IC50`** (recombinant HPGD + PGE2 + NAD⁺, detergent control).
2. **hERG, CYP2C9/2C19/3A4** (hydantoins can induce/inhibit CYPs), and **COX-1/COX-2** counter-screens.
3. **Human CB1/CB2 functional selectivity** confirmation (ensure no CNS cannabinoid modulation; consider `-COOH` peripheralization if active).
