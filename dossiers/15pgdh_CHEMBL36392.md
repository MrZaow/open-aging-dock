# Scientific Audit Dossier: 15pgdh_CHEMBL36392 (CHEMBL36392)

**Target:** Human 15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (`15-PGDH`, ChEMBL `CHEMBL1293255`)  
**Candidate:** `CHEMBL36392` (`PD181795` / `4-(4-phenoxybenzoyl)benzoic acid`) | `BDBM50180894` | PubChem `CID 10087225`  
**InChIKey:** `SQQFOBWKPOREAO-UHFFFAOYSA-N`  
**Canonical SMILES:** `O=C(O)c1ccc(C(=O)c2ccc(Oc3ccccc3)cc2)cc1`  
**Verdict:** **REJECTED_CLINICAL_SAFETY**

---

## 1. Executive Summary
`CHEMBL36392` (`PD181795`) scores `-10.623 kcal/mol` on 15-PGDH (`STABLE_BINDER`, `1.467 A` RMSD, `-33.22 kcal/mol`), `max_tanimoto = 0.2075`, `QED = 0.7078`. However, ChEMBL verifies it as a **potent nanomolar inhibitor of human steroid 5-alpha-reductase type 2 (`Ki = 5.0 nM`, `IC50 = 53.0 nM`, PMIDs `7837223`, `16420060`)**, well below the `100 nM` off-target rejection threshold. Chronic endocrine/DHT suppression is unacceptable for an aging regenerative therapy, yielding **REJECTED_CLINICAL_SAFETY**.

## 2. Physicochemical & Structural Profile
- **Formula / MW:** `C20H14O4`, `318.33 Da` (`alogp = 4.41`, `XLogP = 5.3`, `TPSA = 63.60 A2`, `HBD = 1`, `HBA = 3`, `rtb = 5`).
- **Structural Alerts:** `MLSMR: Ketone (id=1029)`.

## 3. Verified Off-Target Pharmacology (`CHEMBL1128677`, `CHEMBL1147727`)
- **Human 3-oxo-5-alpha-steroid 4-dehydrogenase 2 (`SRD5A2`):** **`Ki = 5.0 nM`** (`pChEMBL = 8.30`, CHO cells, PMID `7837223`); **`IC50 = 53.0 nM`** (`pChEMBL = 7.28`, human prostate homogenate, PMID `16420060`).
- **5-alpha-reductase 1 (`SRD5A1`):** `53%` inhibition at `10 uM` (rat).
- **Cousin:** `CHEMBL35884` (`70%` sim): `SRD5A2 Ki = 35.0 nM`.

## 4. 15-PGDH Docking & MD
- **Docking:** `-10.623 kcal/mol` (`-11.072` / `-10.175`), `15` contacts, `2` polar (`NAD302_A`, `SER138_A`, `GLN148_A`, `PHE185_A`, etc.); MD `1.467 A`.

## 5. Conclusion
Rejected due to potent sub-100 nM (`Ki = 5.0 nM`, `IC50 = 53.0 nM`) human 5-alpha-reductase type 2 off-target activity.