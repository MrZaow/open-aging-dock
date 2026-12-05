# Scientific Audit Dossier: nlrp3_CHEMBL98324 (CHEMBL98324)

**Target:** Human NACHT, LRR and PYD domains-containing protein 3 (`NLRP3`, ChEMBL `CHEMBL1741208`)  
**Candidate:** `CHEMBL98324` | `BDBM50105777` | PubChem `CID 44329509`  
**InChIKey:** `YDIIFVJEPLBNRX-HSVKNGHNSA-N`  
**Canonical SMILES:** `C=C(C)CN1CCC23c4c5ccc(O)c4O[C@H]2C(=O)C2(Cc4ccccc4C2)C[C@@]3(O)C1C5`  
**Verdict:** **REJECTED_CLINICAL_SAFETY**

---

## 1. Executive Summary
Despite favorable NLRP3 docking (`consensus_kcal = -9.884`, cutoff `-9.24`) and MD stability (`STABLE_BINDER`, `1.441 A` RMSD, `-27.77 kcal/mol`), **`CHEMBL98324` is a potent CNS opioid receptor ligand** (`Delta-type opioid receptor Ki = 41.0 nM`, strictly below the `100 nM` off-target rejection threshold). Derived from a 17-(2-methylallyl)-noroxymorphone morphinan series (`PMID 11597422`), it carries major CNS/opioid liability and two ChEMBL structural alerts, warranting **REJECTED_CLINICAL_SAFETY**.

## 2. Physicochemical & Structural Profile
- **Formula / MW:** `C28H29NO4`, `443.54 Da`
- **Lipophilicity / Polarity:** `alogp = 3.09`, `TPSA = 70.00 A2` (BBB-penetrant morphinan)
- **H-bond / Flexibility:** `HBD = 2`, `HBA = 5`, `Rotatable bonds = 2`, `QED = 0.6985`, `0` Ro5 violations
- **Structural Alerts:** `2` ChEMBL alerts: `Dundee: isolated alkene (id=110)` and `MLSMR: Ketone (id=1029)`.

## 3. Verified Off-Target Pharmacology (`CHEMBL1134426`, PMID `11597422`)
- **Delta-type opioid receptor (`CHEMBL236`):** **`Ki = 41.0 nM`** (`pChEMBL = 7.39`, [3H]DADLE displacement) — **< 100 nM off-target failure**.
- **Kappa-type opioid receptor (`CHEMBL237`):** `Ki = 1,000 nM` (`pChEMBL = 6.00`).
- **Mu-type opioid receptor (`CHEMBL233`):** `Ki = 2,000 nM` (`pChEMBL = 5.70`).
- **Cousins (>=70% sim):** `CHEMBL192133` (`76.4%`, Delta `Ki = 40.74 nM`), `CHEMBL399708` (`SPIROINDANYLOXYMORPHONE`, `75.8%`, Delta `Ki = 1.4-3.3 nM`, Mu `Ki = 10.6 nM`, mouse `ED50 = 1.7 nM`).

## 4. NLRP3 Docking & MD
- **Docking:** `-9.884 kcal/mol` (`-9.963` / `-9.805`), `11` contacts, `1` polar (`ALA227_A, ALA228_A, ARG578_A, ASP662_A, GLN624_A, GLU629_A, ILE411_A, LEU628_A, PHE410_A, PRO352_A`).
- **MD:** `STABLE_BINDER`, `1.441 A` RMSD, `-27.77 kcal/mol`.

## 5. Conclusion
Rejected due to potent sub-50 nM Delta-opioid receptor affinity (`Ki = 41.0 nM`) and CNS morphinan pharmacophore.