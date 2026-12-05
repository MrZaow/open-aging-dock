# Scientific Audit Dossier: 15pgdh_CHEMBL49020 (CHEMBL49020)

**Target:** Human 15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (`15-PGDH`, ChEMBL `CHEMBL1293255`)  
**Candidate:** `CHEMBL49020` | PubChem `CID 10991220`  
**InChIKey:** `IOXUQFJVJZKHPO-UHFFFAOYSA-N`  
**Canonical SMILES:** `O=C1NC(Cc2c[nH]c3ccccc23)C(=O)N1CCc1ccccc1`  
**Verdict:** **UNCERTAIN_NEEDS_DATA**

---

## 1. Executive Summary
`CHEMBL49020` achieves `-10.581 kcal/mol` ensemble consensus on 15-PGDH (`STABLE_BINDER`, `1.948 A` RMSD, `-33.99 kcal/mol`), `4` polar contacts including `NAD302_A`, `QED = 0.7053`, and `max_tanimoto = 0.2113`. However, ChEMBL holds only **2** records (`PMID 11960486`, *J. Med. Chem.* 2002): `64.0%` displacement at human `CB1` (`10 uM`) and `CLIP = 2.31`, alongside a `Dundee: hydantoin (id=102)` alert and `0` nM, hERG, or 15-PGDH measurements. Assigned **UNCERTAIN_NEEDS_DATA**.

## 2. Physicochemical & Structural Profile
- **Formula / MW:** `C20H19N3O2`, `333.39 Da` (`alogp = 2.87`, `TPSA = 65.20 A2`, `HBD = 2`, `HBA = 2`, `rtb = 5`, `0` Ro5 violations).
- **Structural Alerts:** `Dundee: hydantoin (id=102)`.

## 3. Verified Pharmacology & Cousins
- **Cannabinoid receptor 1 (`CHEMBL218`):** `64.0%` `[3H]-SR-141716A` displacement at `10 uM` (`CHEMBL1135925`, PMID `11960486`).
- **Cousins (>=70% sim):** `CHEMBL52390` (`87.0%`, CB1 `44.3%` at `10 uM`); `CHEMBL1377843` (`78.3%`, KMT2A `3.16 uM`).
- **Gaps:** `0` nM off-target, hERG, CYP, or 15-PGDH biochemical data.

## 4. 15-PGDH Docking & MD
- **Docking:** `-10.581 kcal/mol` (`-10.822` / `-10.34`), `16` contacts, `4` polar (`NAD302_A`, `GLN148_A`, etc.); MD `1.948 A`.

## 5. Recommended Next Experiments
1. Human 15-PGDH enzymatic IC50.
2. Human CB1/CB2 Ki determination.
3. hERG, CYP, and cytotoxicity profiling.