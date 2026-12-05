# Scientific Audit Dossier: nlrp3_CHEMBL122116 (CHEMBL122116)

**Target:** Human NACHT, LRR and PYD domains-containing protein 3 (`NLRP3`, ChEMBL `CHEMBL1741208`)  
**Candidate:** `CHEMBL122116` | PubChem `CID 10688157`  
**Canonical SMILES:** `Cc1cccc(N2CCN(Cc3ccc4oc(=O)ccc4c3)CC2)c1`  
**InChIKey:** `CNUXCSUXFTXJBN-UHFFFAOYSA-N`  
**Verdict:** **REJECTED_CLINICAL_SAFETY**

---

## 1. Executive Summary
Although `CHEMBL122116` (a coumarin-arylpiperazine) achieved an ensemble Vina docking score of **-9.7 kcal/mol** against the NLRP3 NACHT pocket (beating the `-9.24 kcal/mol` pearl cutoff), it fails on **two independent disqualifiers**:
1. **Experimental MD instability:** In 37 °C OpenMM molecular dynamics, the ligand was classified as **`UNSTABLE_EJECTED`** with a high mean ligand RMSD of **`4.868 Å`** (interaction energy `-48.4 kcal/mol`).
2. **Potent CNS dopaminergic off-target (< 100 nM):** `CHEMBL122116` is a documented **74.0 nM human Dopamine D4 receptor (`CHEMBL219`) ligand** (PMID `10479303`, PubChem `AID 64007`) belonging to a brain-penetrant (`TPSA = 36.69 Å²`) CNS arylpiperazine series (`11–32 nM` D4 analogs). Chronic preventive administration in older adults is clinically unacceptable due to CNS dopaminergic off-target risk and lack of stable NLRP3 binding.

---

## 2. Physicochemical & Structural Profile
Verified from ChEMBL (`CHEMBL122116`):
- **Formula / MW:** `C21H22N2O2`, `334.42 Da`
- **Lipophilicity / Polarity:** `alogp = 3.42`, `TPSA = 36.69 Å²` (high passive BBB permeability risk)
- **H-bond / Flexibility:** `HBD = 0`, `HBA = 4`, `Rotatable bonds = 3`, `Aromatic rings = 3`
- **Drug-likeness:** `0` Lipinski Ro5 violations, `QED = 0.6878` (ChEMBL `0.69`), `NP-likeness = -1.15`
- **Development Status:** Catalog compound (`max_phase = null`, `first_approval = null`, `withdrawn_flag = false`, `black_box_warning = 0`)
- **Structural Alerts:** `0` ChEMBL structural alerts recorded.

---

## 3. Verified Pharmacology, Off-Target & Series Analysis

### 3.1 Direct Bioactivity Data (`CHEMBL122116` / `CID 10688157`)
- **D(4) dopamine receptor (`CHEMBL219`):** `Ki = 74.0 nM` (`pChEMBL = 7.13`) measured by `[3H]spiperone` displacement in cloned human D4.2 receptors expressed in CHO-K1 cells (ChEMBL Document via PMID `10479303`, PubChem `AID 64007`, 1/1 active PubChem bioassay).
- **NLRP3 (`CHEMBL1741208`) experimental activity:** Not tested (`0` records).

### 3.2 Close Structural Cousins (>= 70% Tanimoto in ChEMBL)
All 3 nearest ChEMBL analogs originate from the same D4-selective CNS arylpiperazine series (`PMID 10479303`):
- `CHEMBL431479` (85.4% sim): Human D4 `Ki = 32.0 nM`; D2 & D4 `Ki = 4,400.0 nM` (`Ratio = 137.0`).
- `CHEMBL122049` (77.6% sim): Human D4 `Ki = 11.0 nM`; D2 & D4 `Ki = 5,836.0 nM` (`Ratio = 530.0`), intrinsic activity `0.0%` (`IC50 > 1,000 nM`).
- `CHEMBL121993` (77.1% sim): Human D4 `Ki = 30.0 nM`; D2 & D4 `Ki = 2,170.0 nM` (`Ratio = 72.0`).

### 3.3 Clinical & Geriatric Safety Rationale
Chronic systemic dosing of a low-TPSA (`36.69 Å²`), BBB-penetrant **sub-100 nM D4 dopamine receptor antagonist** (`Ki = 74.0 nM`) creates unwarranted neuropsychiatric, extrapyramidal/behavioral, and cardiovascular-autonomic liabilities in geriatric populations, alongside unmeasured hERG liability common to basic tertiary arylpiperazines.

---

## 4. NLRP3 Pocket Engagement, Docking & MD Assessment
- **Docking (AutoDock Vina):** Consensus **`-9.7 kcal/mol`** (`conf1_kcal = -9.681 kcal/mol` on `7ALV`, `conf2_kcal = -9.718 kcal/mol` on `7PZC`), exceeding the `-9.24 kcal/mol` pearl cutoff (`AUROC = 0.7192`, `EF10 = 1.97`). `max_tanimoto = 0.1892` vs known NLRP3 actives.
- **Contacted Residues (`12` contacts, `1` polar):** `ALA227_A, ALA228_A, ARG578_A, ASP662_A, ILE411_A, LEU413_A, MET661_A, PHE575_A, THR439_A, TYR443_A`.
- **Molecular Dynamics (37 °C OpenMM):** **`UNSTABLE_EJECTED`**, mean ligand RMSD = **`4.868 Å`**, mean protein-ligand interaction energy = `-48.4 kcal/mol`. The single polar contact (`1`) failed to anchor the coumarin-arylpiperazine in the NACHT pocket under thermal motion.

---

## 5. Disposition
Candidate is **rejected (`REJECTED_CLINICAL_SAFETY`)** and excluded from experimental follow-up due to both MD pocket ejection (`4.868 Å`) and potent `74.0 nM` human D4 dopaminergic off-target pharmacology.