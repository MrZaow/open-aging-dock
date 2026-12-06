# Scientific Audit Dossier: nlrp3_AI_DES_9438a047 (`ETP-DEAZA-01`)

**Target:** Human NACHT, LRR and PYD domains-containing protein 3 (`NLRP3`, UniProt `Q96P20`, ChEMBL `CHEMBL1741208`)  
**Candidate:** `ETP-DEAZA-01` (`AI_DES_9438a047`, de-novo AI analog of `ETP-46464`) | Phase: `AI Design` (`@MrZaow`)  
**SMILES:** `CC(C)(C#N)c1ccc(N2C(=O)OCc3ccc4ccc(-c5ccc(C(N)=O)cc5)cc4c32)cc1`  
**Verdict:** **UNCERTAIN_NEEDS_DATA**

---

## 1. Executive Summary
`ETP-DEAZA-01` (`AI_DES_9438a047`) is a completely novel AI-designed small molecule (**`0` hits in ChEMBL at `>=70%` Tanimoto**, **`PubChem CID = 0`**) that achieves the strongest NLRP3 Vina docking score among the three `ETP-*` designs: consensus **`-10.288 kcal/mol`** (`7ALV`: **`-10.446 kcal/mol`**, `7PZC`: **`-10.131 kcal/mol`**, beating the `-9.24 kcal/mol` pearl cutoff by `1.048 kcal/mol`), with **`8` contacts (`3` polar)** across the NACHT allosteric pocket. Crucially, `ETP-DEAZA-01` removes **both `sp2` hinge-binding nitrogens** present in the parent PIKK kinase inhibitor `ETP-46464` (`CHEMBL3334621`), replacing the pyrido-oxazinone core N with a de-aza naphthoxazinone and the pendant quinoline with a `4-carbamoylphenyl` group (`-CONH2`). However, **`md_verdict = null` (MD pending)**, `QED = 0.3915` remains modest, lipophilicity/aromaticity (`4` aromatic rings, `35` heavy atoms) poses aqueous solubility risk, and there is **zero experimental validation**. **UNCERTAIN_NEEDS_DATA** is assigned pending OpenMM MD and NLRP3/PIKK experimental testing.

---

## 2. Structural Novelty, Physicochemical Profile & Parent Comparison
Verified from ChEMBL similarity search, PubChem SMILES lookup, and `CHEMBL3334621` (`ETP-46464`) reference data:
- **Novelty:** `0` ChEMBL compounds at `>=70%` Tanimoto similarity (`sim70_count = 0`); `PubChem CID = 0` (uncatalogued virtual structure); `max_tanimoto = 0.1744` vs. `164` known NLRP3 actives.
- **Composition:** `35` heavy atoms (`29 C`, `3 N`, `3 O`), `4` aromatic rings (naphthalene core `2` + two phenyl rings) plus saturated oxazinone ring, `QED = 0.3915`.
- **De-risking vs. Parent `ETP-46464` (`CHEMBL3334621`):** `ETP-46464` (`C30H22N4O2`, `MW = 470.53 Da`, `ALogP = 7.04`, `QED = 0.28`, `5` aromatic rings) is a nanomolar **PIKK kinase inhibitor** (**`mTOR IC50 = 0.6 nM`**, **`ATR IC50 = 14.0 nM`**, **`ATM IC50 = 36.0 nM`**, **`DNA-PKcs IC50 = 36.0 nM`**, `CHEMBL3352686`/`CHEMBL5346961`). `ETP-DEAZA-01` deletes both the core aza-N and the quinoline hinge-acceptor N while introducing a primary benzamide (`-C(N)=O`), improving `QED` (`0.28 -> 0.3915`) and lowering aromatic ring count (`5 -> 4`), though planar tricyclic aromaticity still creates low-solubility and aggregation risks.

---

## 3. NLRP3 Pocket Engagement & Computational Status
- **Docking (AutoDock Vina):** Consensus **`-10.288 kcal/mol`** (`7ALV`: `-10.446 kcal/mol`; `7PZC`: `-10.131 kcal/mol`, `Δ = 0.315 kcal/mol`).
- **Pocket Contacts (`8` contacts, `3` polar; mapped across 10 listed residues):** `ALA227_A`, `ARG578_A`, `ASP662_A`, `GLN624_A`, `GLU629_A`, `GLY226_A`, `ILE411_A`, `LEU628_A`, `MET661_A`, `PHE410_A` — overlapping key `7ALV`/`7PZC` NACHT pocket residues (`ALA227_A`, `ARG578_A`, `ASP662_A`, `GLU629_A`, `ILE411_A`, `LEU628_A`, `MET661_A`).
- **Molecular Dynamics:** **`md_verdict = null` (MD pending; no OpenMM RMSD or interaction energy yet).**

---

## 4. Recommended Next Experiments
1. **Complete OpenMM MD simulation** on `7ALV` (`ADP702_A` kept cofactor) to verify pose RMSD stability and hydrogen-bond persistence of the benzamide `-CONH2` with `ARG578_A`/`GLU629_A`/`ASP662_A`.
2. **Custom synthesis & NLRP3 inflammasome assay:** IL-1beta / caspase-1 inhibition `IC50` in LPS + nigericin-stimulated THP-1/BMDM macrophages (with MCC950 control) and kinetic aqueous solubility check.
3. **PIKK kinase counter-screen (`mTOR`, `ATR`, `ATM`, `DNA-PKcs`):** Confirm that removal of the hinge-binding nitrogens abolishes the `0.6–36 nM` PIKK activity of `ETP-46464`.