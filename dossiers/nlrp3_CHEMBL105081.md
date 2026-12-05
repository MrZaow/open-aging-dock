# Scientific Audit Dossier: nlrp3_CHEMBL105081 (CHEMBL105081)

**Target:** Human NACHT, LRR and PYD domains-containing protein 3 (`NLRP3`, ChEMBL `CHEMBL1741208`)  
**Candidate:** `CHEMBL105081` (`7 alpha-Spirobenzocyclohexylnaltrexone`) | `BDBM50059994` | PubChem `CID 44334847`  
**InChIKey:** `XALNSWJGDWVXQW-DMKPSNCHSA-N`  
**Canonical SMILES:** `O=C1[C@@H]2Oc3c(O)ccc4c3C23CCN(CC2CC2)C(C4)[C@]3(O)C[C@@]12CCc1ccccc1C2`  
**Verdict:** **REJECTED_CLINICAL_SAFETY**

---

## 1. Executive Summary
Although `CHEMBL105081` docks at `-9.79 kcal/mol` on NLRP3 (`STABLE_BINDER`, `2.395 A` RMSD, `-33.78 kcal/mol`), it is **7alpha-spirobenzocyclohexylnaltrexone**, an ultra-potent **picomolar Delta-opioid receptor ligand (`Ki = 0.0041 nM`)** and **sub-nanomolar Mu-opioid receptor ligand (`Ki = 0.72 nM`, `pChEMBL = 9.14`)** (PMID `9301669`). Rejected immediately under **REJECTED_CLINICAL_SAFETY**.

## 2. Physicochemical & Structural Profile
- **Formula / MW:** `C29H31NO4`, `457.57 Da` (`alogp = 3.31`, `TPSA = 70.00 A2`, `HBD = 2`, `HBA = 5`, `rtb = 2`, `QED = 0.7243`).
- **Structural Alerts:** `MLSMR: Ketone (id=1029)`.

## 3. Verified Off-Target Pharmacology (`CHEMBL1130152`, PMID `9301669`)
- **Delta-type opioid receptor:** **`Ki = 0.0041 nM`** (`IC50 ratio = 7.4` in mouse vas deferens).
- **Mu-type opioid receptor:** **`Ki = 0.72 nM`** (`pChEMBL = 9.14`).
- **Kappa-type opioid receptor:** `Ki = 147.0 nM` (`pChEMBL = 6.83`).
- **Duplicate / Cousins:** `CHEMBL101694` (`100%`), `CHEMBL610293` (`90.8%`, Delta `Ke = 0.78 nM`, Mu `Ke = 4.2 nM`).

## 4. NLRP3 Docking & MD
- **Docking:** `-9.79 kcal/mol` (`-10.323` / `-9.257`), `7` contacts, `1` polar; MD `2.395 A`.

## 5. Conclusion
Unsuitable for NLRP3 aging program due to 4.1 pM Delta-opioid and 0.72 nM Mu-opioid potency.