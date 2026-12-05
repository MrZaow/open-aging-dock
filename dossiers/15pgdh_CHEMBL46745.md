# Scientific Audit Dossier: 15pgdh_CHEMBL46745 (`CHEMBL46745`)

**Target:** Human 15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (`15-PGDH`, gene `HPGD`, UniProt `P15428`, ChEMBL `CHEMBL1293255`)  
**Candidate:** `CHEMBL46745` | PubChem `CID 465670` | Catalog (`max_phase = null`)  
**SMILES:** `O=C(COc1ccc(F)cc1C(=O)c1ccccc1)Nc1ccccc1`  
**InChIKey:** `YOFWGCVHYUMKOS-UHFFFAOYSA-N`  
**Verdict:** **REJECTED_CLINICAL_SAFETY**

---

## 1. Executive Summary
`CHEMBL46745` is `2-(2-benzoyl-4-fluorophenoxy)-N-phenylacetamide` (`C21H16FNO3`, `349.36 Da`). Although it scores `-10.366 kcal/mol` on 15-PGDH (`9PFL` `-10.145`, `9PFM` `-10.587`) with `STABLE_BINDER` MD (`1.115 Å`), ChEMBL bioactivity data (`CHEMBL1128355`, PMID `7538590`) reveal that it is a **potent non-nucleoside HIV-1 reverse transcriptase inhibitor (NNRTI)** with **`IC50 = 0.003 ug/mL` (`~8.6 nM`)** against HIV-1 RT (`CHEMBL247`), **`IC50 = 0.006 ug/mL` (`~17 nM`)** against p24 antigen formation, and **`IC50 = 0.014 ug/mL` (`~40 nM`)** against syncytia formation in human C8166 cells, alongside cellular cytotoxicity in uninfected human MT-4 T-cells (`IC50 = 10.0 ug/mL`, `~28.6 uM`). It also carries an `MLSMR Ketone` benzophenone alert (`alert_id: 1029`), and its close NNRTI cousin `CHEMBL296939` (`2.0 nM` HIV-1) exhibits rapid metabolic clearance (`mouse T1/2 < 0.25 hr`). Sub-10 nM antiretroviral pharmacology and T-cell cytotoxicity preclude chronic geroprotective repurposing.

---

## 2. Physicochemical & Structural Profile
Verified from ChEMBL (`CHEMBL46745`):
- **Formula / MW:** `C21H16FNO3`, `349.36 Da`
- **Lipophilicity / Polarity:** `ALogP = 4.07`, `PSA = 55.40 Å²`
- **H-bond / Flexibility:** `HBD = 1`, `HBA = 3`, `Rotatable bonds = 6`, `Aromatic rings = 3`
- **Drug-likeness:** `0` Lipinski Ro5 violations, `QED = 0.6826` (ChEMBL `0.68`), `NP-likeness = -1.60`
- **Development Status:** Catalog compound (`max_phase = null`, `first_approval = null`, `withdrawn_flag = false`, `black_box_warning = 0`)
- **Structural Alerts (`1` ChEMBL alert):**
  1. `MLSMR` **`Ketone`** (`alert_id: 1029`, priority `3`, SMARTS `[#6]-C(=O)-[#6]`) — diaryl benzophenone ketone motif.

---

## 3. Verified Pharmacology, Off-Target & Series Analysis

### 3.1 Direct Bioactivity Data (`CHEMBL46745` / `CID 465670`)
Five ChEMBL records exist from Document `CHEMBL1128355` (*J. Med. Chem.* 1995, PMID `7538590`):
- **HIV-1 Reverse Transcriptase (`CHEMBL247`):** **`IC50 = 0.003 ug/mL`** (`~8.6 nM` at MW 349.36, assay `CHEMBL802407`).
- **C8166 cells (`CHEMBL614533`, `Homo sapiens`) — p24 antigen formation:** **`IC50 = 0.006 ug/mL`** (`~17 nM`, assay `CHEMBL650524`).
- **C8166 cells (`CHEMBL614533`, `Homo sapiens`) — syncytia formation:** **`IC50 = 0.014 ug/mL`** (`~40 nM`, assay `CHEMBL876057`).
- **HIV-1 strain RF in MT-4 cells (`CHEMBL378`):** `IC50 = 0.09 ug/mL` (`~258 nM`, assay `CHEMBL711619`).
- **Uninfected human MT-4 T-cell cytotoxicity (`CHEMBL388`):** `IC50 = 10.0 ug/mL` (`~28.6 uM`, assay `CHEMBL714765`).
- **15-PGDH (`CHEMBL1293255`) experimental data:** `0` records.

### 3.2 Close Structural Cousins (`>= 70%` Similarity in ChEMBL)
- **`CHEMBL296939` (`73.9%` sim):** Potent NNRTI (`HIV-1 RT = 0.01 ug/mL`, `HIV-1 RF = 0.0004 ug/mL`, `p24 = 0.0012 ug/mL`, `syncytia = 0.0002 ug/mL`, `HIV-1 IC50 = 2.0 nM` in `CHEMBL1156569` PMID `18665583`), with rapid clearance (`mouse T1/2 < 0.25 hr`, PMID `7538590`) and MT-4 toxicity (`> 0.005 ug/mL`).

### 3.3 Clinical & Geriatric Safety Assessment
Deploying an `8.6 nM` NNRTI antiretroviral with measurable human T-cell cytotoxicity (`10 ug/mL`), benzophenone ketone liability (`alert 1029`), and poor metabolic half-life (`<0.25 hr` in series) for chronic anti-aging use is clinically unacceptable and risks inducing HIV drug resistance in co-infected populations.

---

## 4. 15-PGDH Pocket Engagement, Docking & MD Assessment
- **Docking (AutoDock Vina):** Consensus **`-10.366 kcal/mol`** (`9PFL`: `-10.145 kcal/mol`, `9PFM`: `-10.587 kcal/mol`), passing the `-9.74 kcal/mol` cutoff.
- **Contacted Residues (`17` contacts, `1` polar):** `ALA140_A, GLN147_A, GLN148_A, GLY184_A, ILE190_A, ILE194_A, ILE210_A, LEU139_A, LEU191_A, MET143_A`.
- **Molecular Dynamics (OpenMM, 37 °C):** `STABLE_BINDER`, mean RMSD `1.115 Å`, interaction energy `-29.85 kcal/mol`.

---

## 5. Verdict Justification
**`REJECTED_CLINICAL_SAFETY`**: Potent `~8.6 nM` (`0.003 ug/mL`) HIV-1 reverse transcriptase inhibitor (PMID `7538590`) with `17–40 nM` antiviral cellular activity, `10 ug/mL` MT-4 cytotoxicity, `MLSMR Ketone` alert (`1029`), and `<0.25 hr` series half-life.
