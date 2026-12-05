# Scientific Audit Dossier: nlrp3_CHEMBL94669 (CHEMBL94669)

**Target:** Human NACHT, LRR and PYD domains-containing protein 3 (`NLRP3`, ChEMBL `CHEMBL1741208`)  
**Candidate:** `CHEMBL94669` | PubChem `CID 275905`  
**Canonical SMILES:** `CC1(C)N=C(N)N=C(N)N1c1ccc(CCc2ccc(S(=O)(=O)F)cc2)c(Cl)c1`  
**InChIKey:** `DRXFUCPIPWOMGU-UHFFFAOYSA-N`  
**Verdict:** **REJECTED_CLINICAL_SAFETY**

---

## 1. Executive Summary
`CHEMBL94669` is a Baker's antifol-type 4,6-diamino-1,2-dihydro-1,3,5-triazine bearing a **covalent electrophilic sulfonyl fluoride (`-SO2F`) warhead**. Despite an ensemble Vina score of **-9.62 kcal/mol** in the NLRP3 NACHT pocket, it is decisively disqualified on clinical safety grounds:
1. **Potent Dihydrofolate Reductase (DHFR) antifolate activity:** Inhibits L1210 leukemia DHFR (`CHEMBL4564`) with **`Log 1/C = 7.85`** (~14 nM equivalent, PMID `1895302`), in a cytotoxic antifolate series with `1.0–22.4 nM` mammalian DHFR analogs (`CHEMBL33697`) and sub-micromolar tumor cell cytotoxicity (`HL-60 GI50 = 365.59 nM`).
2. **Reactive electrophilic warhead (6 ChEMBL structural alerts):** The `-SO2F` sulfonyl fluoride triggers 6 reactive-halide alerts across Glaxo, BMS, and MLSMR sets, causing non-specific covalent modification of serine/threonine/tyrosine/lysine side chains in vivo.

---

## 2. Physicochemical & Structural Profile
Verified from ChEMBL (`CHEMBL94669`):
- **Formula / MW:** `C19H21ClFN5O2S`, `437.93 Da`
- **Lipophilicity / Polarity:** `alogp = 2.97`, `TPSA = 114.14 Å²`
- **H-bond / Flexibility:** `HBD = 2`, `HBA = 7`, `Rotatable bonds = 5`, `Aromatic rings = 2`
- **Drug-likeness:** `0` Lipinski Ro5 violations, `QED = 0.6977` (ChEMBL `0.70`), `NP-likeness = -0.39`
- **Development Status:** Catalog compound (`max_phase = null`, `first_approval = null`, `withdrawn_flag = false`, `black_box_warning = 0`)
- **Structural Alerts (`6` ChEMBL alerts):**
  - `Glaxo:R2 Acid halides` (`alert_id = 2`, SMARTS `[S,C](=[O,S])[F,Br,Cl,I]`)
  - `Glaxo:R22 P/S Halides` (`alert_id = 22`, SMARTS `[P,S][Cl,Br,F,I]`)
  - `BMS:halogen_heteroatom` (`alert_id = 252`, SMARTS `[!C;!c;!H][F,Cl,Br,I]`)
  - `BMS:sulfonyl_halide` (`alert_id = 317`, SMARTS `S(=O)(=O)[F,Cl,Br,I]`)
  - `MLSMR:acid halide` (`alert_id = 999`, SMARTS `[S,C](=[O,S])[F,Br,Cl,I]`)
  - `MLSMR:P/S halide` (`alert_id = 1001`, SMARTS `[P,S][F,Cl,Br,I]`)

---

## 3. Verified Pharmacology, Off-Target & Series Analysis

### 3.1 Direct Bioactivity Data (`CHEMBL94669` / `CID 275905`)
- **Dihydrofolate reductase (`CHEMBL4564`, L1210 leukemia):** `Log 1/C = 7.85` (equivalent to `~14.1 nM` molar IC50/Ki; `PMID 1895302`, unit `Log 1/C` without `pChEMBL` normalization).
- **PubChem BioAssays:** `1` total record (`active = 0` due to `Log 1/C` annotation).
- **NLRP3 (`CHEMBL1741208`) experimental activity:** Not tested (`0` records).

### 3.2 Close Structural Cousins (>= 70% Tanimoto in ChEMBL)
- `CHEMBL95341` (89.1% sim): DHFR (`CHEMBL4564`) `Log 1/C = 8.14` (`PMID 1895302`).
- `CHEMBL97238` (86.8% sim): DHFR (`CHEMBL4564`) `Log 1/C = 8.33` (`PMID 1895302`).
- `CHEMBL33697` (80.4% sim): DHFR `CHEMBL1809` `Ki = 1.023 nM`, mammalian/human DHFR `CHEMBL202` `Ki = 22.39 nM` (`PMID 7699713`), `Log 1/C = 7.77` (`PMID 1895302`).
- `CHEMBL1995362` (80.4% sim): Broad NCI-60 antiproliferative cytotoxicity (`HL-60 GI50 = 365.59 nM`, `MDA-N GI50 = 916.22 nM`, `SN12C GI50 = 1,158.78 nM`, `CHEMBL1201862`).

### 3.3 Clinical & Geriatric Safety Rationale
Antifolate DHFR inhibition causes severe dose-limiting hematologic (myelosuppression, pancytopenia), gastrointestinal (mucositis), and hepatic toxicity—compounded here by an irreversible covalent sulfonyl fluoride (`-SO2F`) electrophile capable of promiscuous protein adduct formation and immunogenicity. Completely unsuitable for chronic anti-aging prophylaxis.

---

## 4. NLRP3 Pocket Engagement & Docking Assessment
- **Docking (AutoDock Vina):** Consensus **`-9.62 kcal/mol`** (`conf1_kcal = -9.81 kcal/mol` on `7ALV`, `conf2_kcal = -9.431 kcal/mol` on `7PZC`), exceeding the `-9.24 kcal/mol` cutoff (`max_tanimoto = 0.1485`).
- **Contacted Residues (`16` contacts, `2` polar):** `ALA227_A, ALA228_A, ARG578_A, ASP662_A, GLN624_A, GLU629_A, ILE411_A, LEU413_A, LEU628_A, PRO352_A`.
- **MD Status:** Not run (`null`).

---

## 5. Disposition
Candidate is **rejected (`REJECTED_CLINICAL_SAFETY`)** due to potent DHFR antifolate/cytotoxic pharmacology (`Log 1/C = 7.85`, `PMID 1895302`) and a reactive covalent sulfonyl fluoride warhead (`6` structural alerts).