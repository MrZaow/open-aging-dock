# Scientific Audit Dossier: 15pgdh_CHEMBL59594 (CHEMBL59594)

**Target:** Human 15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (`15-PGDH`, gene `HPGD`, UniProt `P15428`, ChEMBL `CHEMBL1293255`)  
**Candidate:** `CHEMBL59594` | PubChem `CID 44301858`  
**Chemical Class:** 5-Cyano-3-[2-(4-benzamidopiperidin-1-yl)ethyl]indole (5-cyano indoramin analogue)  
**Canonical SMILES:** `N#Cc1ccc2[nH]cc(CCN3CCC(NC(=O)c4ccccc4)CC3)c2c1`  
**InChIKey:** `SBVDIWKLOVZYPR-UHFFFAOYSA-N`  
**Verdict:** **UNCERTAIN_NEEDS_DATA**

---

## 1. Executive Summary
`CHEMBL59594` is a clean, alert-free (`0` ChEMBL structural alerts), drug-like (`QED = 0.7202`, `0` Lipinski violations) small molecule exhibiting strong 15-PGDH pocket engagement (consensus **-10.716 kcal/mol**, beating the `-9.74 kcal/mol` pearl cutoff; **18** heavy-atom contacts including **4 polar** contacts and `NAD302_A`; 37 °C OpenMM MD **STABLE_BINDER**, mean RMSD **1.174 Å**, interaction energy **-39.76 kcal/mol**) and high novelty (`max_tanimoto = 0.241`). However, experimental pharmacology is almost entirely uncharacterized: only **1** bioactivity record exists in ChEMBL/PubChem (`Substance-K / NK2 receptor Ki = 1,584.89 nM`, Cooper et al., *Bioorg. Med. Chem. Lett.* 1994), with **zero** 15-PGDH, hERG, CYP450, or cytotoxicity measurements. Because `CHEMBL59594` is a **74.1% Tanimoto analogue of the approved α1-adrenergic antagonist indoramin (`CHEMBL279516`, Phase 4)**—which causes blood-pressure lowering and orthostatic hypotension—**UNCERTAIN_NEEDS_DATA** is assigned pending 15-PGDH enzymatic validation and α1-AR/hERG counter-screening.

---

## 2. Physicochemical & Structural Profile
Verified from ChEMBL (`CHEMBL59594`):
- **Formula / MW:** `C23H24N4O`, `372.47 Da`
- **Lipophilicity / Polarity:** `alogp = 3.48`, `TPSA = 71.92 Å²`
- **H-bond / Flexibility:** `HBD = 2`, `HBA = 3`, `Rotatable bonds = 5`, `Aromatic rings = 3`
- **Drug-likeness:** `0` Lipinski Ro5 violations, `QED = 0.7202` (ChEMBL `0.72`), `NP-likeness = -1.35`
- **Development Status:** Preclinical catalog compound (`max_phase = null`, `withdrawn_flag = false`, `black_box_warning = 0`)
- **Structural Alerts:** **`0`** ChEMBL alerts (clean across Dundee, Glaxo, BMS, MLSMR, and PAINS filters).

---

## 3. Verified Pharmacology, Off-Target & Series Analysis

### 3.1 Direct Bioactivity Data (`CHEMBL59594` / `CID 44301858`)
Only **1** bioactivity record exists in ChEMBL (`CHEMBL1127949`) and PubChem (`AID 212062`), from Cooper et al. (*Bioorg. Med. Chem. Lett.* 1994, "GR159897 and related analogues as highly potent, orally active non-peptide neurokinin NK2 receptor antagonists"):
- **Substance-K / Neurokinin NK2 receptor (`CHEMBL4554`, rat colon membrane):** `Ki = 1,584.89 nM` (`1.58 µM`, `pChEMBL = 5.80`, displacement of `[3H]GR-100679`).
- **Verified off-targets < 100 nM:** None.
- **15-PGDH (`CHEMBL1293255`) experimental activity:** `0` records.
- **Safety / ADMET data:** `0` records for α1-adrenoceptors, hERG, CYP450, or cell viability.

### 3.2 Close Structural Cousins (>= 70% Tanimoto in ChEMBL)
The two nearest ChEMBL cousins (`74.1%` similarity) are **indoramin (`CHEMBL279516`)** and **indoramin hydrochloride (`CHEMBL2104941`)**, an **approved Phase 4** α1-adrenergic receptor antagonist (`N-[1-[2-(1H-indol-3-yl)ethyl]piperidin-4-yl]benzamide`):
- `CHEMBL279516` (`INDORAMIN`, Phase 4): documented in vivo blood pressure lowering in `Rattus norvegicus` (`PMID 7401114`, `-38% to -45%` BP fall).
- `CHEMBL2104941` (`INDORAMIN HYDROCHLORIDE`, Phase 4): hypotensive activity in rats (`PMID 536994, 628008, 915910`) and weak `TDP1` qHTS hits (`23.7–33.5 µM`).

### 3.3 Translational & Class Safety Considerations
Adding a 5-cyano substituent to the indole ring of indoramin may modulate α1-adrenoceptor affinity, but the basic piperidine + 3-(2-aminoethyl)indole + benzamide core preserves the canonical **α1-AR antagonist** and **hERG potassium channel** pharmacophore. Unintended peripheral vasodilation / orthostatic hypotension in aged patients would be a major clinical hazard unless α1-AR selectivity (>100-fold over 15-PGDH) is demonstrated.

---

## 4. 15-PGDH Pocket Engagement, Docking & MD Assessment
- **Docking (AutoDock Vina 1.2.7):** Consensus **`-10.716 kcal/mol`** (`conf1_kcal = -11.223 kcal/mol` on `9PFL`, `conf2_kcal = -10.209 kcal/mol` on `9PFM`; `Δ = 1.014 kcal/mol`), beating the 15-PGDH pearl cutoff (`-9.74 kcal/mol`; target `AUROC = 0.7679`, `EF10 = 1.97`).
- **Contacted Residues (`18` heavy-atom contacts, `4` polar):** `ALA140_A, ASN95_A, GLN148_A, GLY184_A, ILE190_A, ILE194_A, LEU139_A, LEU191_A, MET143_A, NAD302_A`. Deeply occupies the hydrophobic substrate tunnel and forms polar contacts near `NAD302_A` and `GLN148_A`, though catalytic `SER138_A` and `TYR151_A` are outside the contact list.
- **Molecular Dynamics (37 °C OpenMM):** `STABLE_BINDER`, mean RMSD = **`1.174 Å`**, mean interaction energy = **`-39.76 kcal/mol`** (one of the strongest MD interaction energies in the batch).

---

## 5. Recommended Next Experiments
1. **Primary 15-PGDH enzymatic assay:** Measure human recombinant 15-PGDH `IC50` (and cellular PGE2 elevation in aged myoblasts/macrophages).
2. **α1-Adrenergic counter-screen:** Test human `ADRA1A`, `ADRA1B`, and `ADRA1D` binding/functional antagonism (`IC50` vs. indoramin benchmark).
3. **Cardiac & metabolic safety:** Run `hERG` patch-clamp `IC50`, CYP2D6/3A4 inhibition, and human microsome stability.