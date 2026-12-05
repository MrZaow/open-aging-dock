# Scientific Audit Dossier: 15pgdh_CHEMBL57515 (`CHEMBL57515`)

**Target:** Human 15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (`15-PGDH`, gene `HPGD`, UniProt `P15428`, ChEMBL `CHEMBL1293255`)  
**Candidate:** `CHEMBL57515` | PubChem `CID 15052914` | Catalog (`max_phase = null`)  
**SMILES:** `O=c1cnn(-c2ccc(Cc3ccc(Cl)cc3)c(Cl)c2)c(=O)[nH]1`  
**InChIKey:** `YHHAXGIUYARGGZ-UHFFFAOYSA-N`  
**Verdict:** **UNCERTAIN_NEEDS_DATA**

---

## 1. Executive Summary
`CHEMBL57515` is a 1,2,4-triazine-3,5-dione (6-azauracil) dichlorobenzylphenyl derivative (`C16H11Cl2N3O2`, `348.19 Da`) exhibiting strong computational binding to 15-PGDH (consensus Vina **`-10.488 kcal/mol`**, `9PFL` `-10.272`, `9PFM` `-10.704`; 37 °C OpenMM MD **`STABLE_BINDER`**, tight mean RMSD **`1.064 Å`**, mean interaction energy **`-34.15 kcal/mol`**), `3` polar contacts including catalytic **`SER138_A`**, high drug-likeness (`QED = 0.7915`, `0` Ro5 violations), `0` ChEMBL structural alerts, and high 2D novelty (`max_tanimoto = 0.2206`). Experimental data in ChEMBL are limited exclusively to avian *in vivo* anticoccidial feeding studies against *Eimeria tenella* (`Log 1/MEC = 1.64`, `MEC = 8.0 ppm`, PMIDs `1635056`, `8411009`, `2061927`). Because zero human 15-PGDH, mammalian off-target, hERG, CYP, or cytotoxicity data exist, it is prioritized as **UNCERTAIN_NEEDS_DATA**.

---

## 2. Physicochemical & Structural Profile
Verified from ChEMBL (`CHEMBL57515`):
- **Formula / MW:** `C16H11Cl2N3O2`, `348.19 Da`
- **Lipophilicity / Polarity:** `ALogP = 2.82`, `PSA = 67.75 Å²`
- **H-bond / Flexibility:** `HBD = 1`, `HBA = 4`, `Rotatable bonds = 3`, `Aromatic rings = 3`
- **Drug-likeness:** `0` Lipinski Ro5 violations, `QED = 0.7915` (ChEMBL `0.79`), `NP-likeness = -1.41`
- **Development Status:** Catalog compound (`max_phase = null`, `first_approval = null`, `withdrawn_flag = false`, `black_box_warning = 0`)
- **Structural Alerts:** `0` alerts in ChEMBL (`compound_structural_alert` empty).
- **ADMET Note:** Balanced lipophilicity (`ALogP = 2.82`) and moderate `PSA = 67.75 Å²` with an ionizable triazinedione NH favor good oral drug-likeness; metabolic/CYP and hERG liability must be measured experimentally.

---

## 3. Verified Pharmacology, Off-Target & Series Analysis

### 3.1 Direct Bioactivity Data (`CHEMBL57515` / `CID 15052914`)
Three ChEMBL bioactivity records exist across three *J. Med. Chem.* publications (`1991–1993`):
- **Anti-coccidial activity against *Eimeria tenella* (`CHEMBL612854`, `CHEMBL1125474`, PMID `1635056`, 1992):** `Log 1/MEC = 1.64` (minimum effective concentration in mmol/kg of chick feed, assay `CHEMBL661773`).
- ***Gallus gallus* anticoccidial screen (`CHEMBL613109`, `CHEMBL1126835`, PMID `8411009`, 1993):** `Log 1/MEC = 1.64` (assay `CHEMBL661774`).
- **Anticoccidial feed assay (`CHEMBL3879801`, `CHEMBL1125267`, PMID `2061927`, 1991):** `MEC = 8.0 p.p.m.` (assay `CHEMBL648504`).
- **PubChem BioAssays:** `3` assay records under `CID 15052914` (matching the three *J. Med. Chem.* anticoccidial entries).
- **15-PGDH (`CHEMBL1293255`) experimental data:** `0` records.

### 3.2 Close Structural Cousin (`>= 70%` Similarity in ChEMBL)
- **`CHEMBL57212` (`73.9%` similarity):** More potent anticoccidial analog from the same three papers (`Log 1/MEC = 3.18`, `MEC = 0.25 p.p.m.`, PMIDs `1635056`, `8411009`, `2061927`).

### 3.3 Safety & Data Gaps
No mammalian receptor, enzyme, ion channel, COX-1/2, hERG, CYP450, Ames, or cellular toxicity records exist in ChEMBL or PubChem. Notably, `6-azauracil` scaffolds related to diclazuril/clazuril can vary widely in pyrimidine/purine enzyme selectivity and plasma half-life, requiring direct human safety profiling.

---

## 4. 15-PGDH Pocket Engagement, Docking & MD Assessment
- **Docking (AutoDock Vina):** Consensus **`-10.488 kcal/mol`** (`9PFL`: `-10.272 kcal/mol`, `9PFM`: `-10.704 kcal/mol`), beating the `-9.74 kcal/mol` cutoff by `0.748 kcal/mol`.
- **Contacted Residues (`11` contacts, `3` polar):** `GLN147_A, GLY184_A, ILE210_A, LEU139_A, MET213_A, PHE185_A, SER138_A, SER248_A, THR246_A, TYR217_A` — forming `3` polar contacts and engaging catalytic **`SER138_A`** plus `THR246_A`/`SER248_A`/`TYR217_A`.
- **Molecular Dynamics (OpenMM, 37 °C):** **`STABLE_BINDER`**, very tight mean RMSD **`1.064 Å`**, strong mean interaction energy **`-34.15 kcal/mol`**.

---

## 5. Recommended Next Experiments
1. **Human 15-PGDH enzymatic `IC50`** (recombinant HPGD with PGE2 + NAD⁺, detergent control) — high priority given `SER138_A` engagement, `1.064 Å` MD, `QED 0.7915`, and `0` alerts.
2. **hERG, CYP450 (3A4/2D6/2C9), and HepG2 cytotoxicity + Ames** safety screen.
3. **COX-1/COX-2 and pyrimidine-metabolism (UMP synthase / DHODH) counter-screens** to verify selectivity and preserve PGE2 synthesis.
