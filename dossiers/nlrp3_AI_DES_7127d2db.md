# Scientific Audit Dossier: nlrp3_AI_DES_7127d2db (`ETP-OH-02`)

**Target:** Human NACHT, LRR and PYD domains-containing protein 3 (`NLRP3`, UniProt `Q96P20`, ChEMBL `CHEMBL1741208`)  
**Candidate:** `ETP-OH-02` (`AI_DES_7127d2db`, de-novo AI analog of `ETP-46464`) | Phase: `AI Design` (`@MrZaow`)  
**SMILES:** `CC(C)(O)c1ccc(N2C(=O)OCc3ccc4ccc(-c5ccc(F)cc5)cc4c32)cc1`  
**Verdict:** **UNCERTAIN_NEEDS_DATA**

---

## 1. Executive Summary
`ETP-OH-02` (`AI_DES_7127d2db`) is a novel virtual AI design (**`0` ChEMBL hits at `>=70%` Tanimoto**, **`PubChem CID = 0`**) that achieves **`-10.009 kcal/mol`** consensus Vina docking on NLRP3 (`7ALV`: **`-10.418 kcal/mol`**, `7PZC`: **`-9.601 kcal/mol`**, exceeding the `-9.24 kcal/mol` pearl cutoff by `0.769 kcal/mol`), forming **`9` contacts (`3` polar)** in the NACHT pocket. Like `ETP-DEAZA-01`, `ETP-OH-02` removes both `sp2` hinge-binding nitrogens of the parent PIKK inhibitor `ETP-46464` (`CHEMBL3334621`), replacing the pyrido-oxazinone core N with a de-aza naphthoxazinone, the pendant quinoline with a metabolically blocked `4-fluorophenyl` ring, and the `2-cyanopropan-2-yl` moiety with a tertiary alcohol (`2-hydroxypropan-2-yl`). However, **`md_verdict = null` (MD pending)**, `QED = 0.3976` remains modest, the lipophilic `4-fluorophenyl`-naphthalene core raises aqueous solubility concerns, and **zero experimental data exist**. **UNCERTAIN_NEEDS_DATA** is assigned pending MD and wet-lab validation.

---

## 2. Structural Novelty, Physicochemical Profile & Parent Comparison
Verified from ChEMBL similarity search, PubChem SMILES lookup, and `CHEMBL3334621` (`ETP-46464`) reference data:
- **Novelty:** `0` ChEMBL compounds at `>=70%` Tanimoto similarity (`sim70_count = 0`); `PubChem CID = 0` (not indexed in PubChem); `max_tanimoto = 0.2051` vs. `164` known NLRP3 actives.
- **Composition:** `32` heavy atoms (`27 C`, `1 N`, `3 O`, `1 F`), `4` aromatic rings (naphthalene core `2` + two phenyl rings) plus saturated oxazinone ring, `QED = 0.3976` (highest QED among the three `ETP-*` designs).
- **De-risking vs. Parent `ETP-46464` (`CHEMBL3334621`):** Parent `ETP-46464` (`C30H22N4O2`, `MW = 470.53 Da`, `ALogP = 7.04`, `QED = 0.28`, `5` aromatic rings) potently inhibits **`mTOR` (`0.6 nM`)**, **`ATR` (`14.0 nM`)**, **`ATM` (`36.0 nM`)**, and **`DNA-PKcs` (`36.0 nM`)**. `ETP-OH-02` removes both kinase hinge-binding `sp2` nitrogens, lowers heavy-atom (`36 -> 32`) and aromatic-ring (`5 -> 4`) counts, and adds an H-bond donor (`-C(CH3)2OH`), though the apolar `4-fluorophenyl`-naphthalene unit retains high lipophilicity and potential solubility limitations.

---

## 3. NLRP3 Pocket Engagement & Computational Status
- **Docking (AutoDock Vina):** Consensus **`-10.009 kcal/mol`** (`7ALV`: `-10.418 kcal/mol`; `7PZC`: `-9.601 kcal/mol`, `Δ = 0.817 kcal/mol`).
- **Pocket Contacts (`9` contacts, `3` polar):** `ALA227_A`, `ARG578_A`, `ASP662_A`, `ILE411_A`, `MET661_A`, `PHE410_A`, `PRO352_A`, `TYR632_A`, `VAL353_A`. Engages the core Walker-A/NACHT crevice (`ALA227_A`, `ARG578_A`, `ASP662_A`, `TYR632_A`, `PRO352_A`, `VAL353_A`), with slightly stronger preference for the higher-resolution `7ALV` (`2.84 Å`) conformation over `7PZC` (`3.9 Å`).
- **Molecular Dynamics:** **`md_verdict = null` (MD pending; no OpenMM RMSD or interaction energy yet).**

---

## 4. Recommended Next Experiments
1. **Run OpenMM MD** on `7ALV` (`ADP702_A` cofactor) to confirm binding stability (`RMSD < 2.0 Å`) and assess whether the tertiary `-OH` forms a stable H-bond with `ARG578_A` or `ASP662_A`.
2. **Synthesis & NLRP3 cellular potency:** Test IL-1beta release and ASC speck formation in THP-1/BMDM cells (+/- MCC950 benchmark), plus kinetic solubility and mouse/human microsome stability (checking benzylic/aryl carbamate and tertiary alcohol metabolism).
3. **PIKK selectivity check (`mTOR`, `ATR`, `ATM`, `DNA-PKcs`):** Verify complete ablation of `ETP-46464` kinase inhibition.