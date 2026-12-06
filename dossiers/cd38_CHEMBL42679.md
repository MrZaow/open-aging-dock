# Scientific Audit Dossier: cd38_CHEMBL42679 (`CHEMBL42679`)

**Target:** Human ADP-ribosyl cyclase/cyclic ADP-ribose hydrolase 1 (`CD38`, UniProt `P28907`, ChEMBL `CHEMBL4660`)  
**Candidate:** `CHEMBL42679` (`Catalog`, `ChEMBL37`)  
**SMILES:** `O=C1CC(Cc2ccccc2)C(=O)N1OS(=O)(=O)c1ccc2ccccc2c1` | **InChIKey:** `GYWSTFSOYNDFSY-UHFFFAOYSA-N`  
**Verdict:** **REJECTED_CLINICAL_SAFETY**

---

## 1. Executive Summary
`CHEMBL42679` is a 3-benzyl-N-(naphthalen-2-ylsulfonyloxy)succinimide that passes CD38 Vina docking (**`-10.675 kcal/mol`** consensus; `4XJT`: **`-10.81 kcal/mol`**, `4XJS`: **`-10.541 kcal/mol`**, `7` contacts / `2` polar) and OpenMM MD (**`STABLE_BINDER`**, `mean RMSD = 1.195 Å`, `mean interaction = -21.39 kcal/mol`). However, it fails structural-safety and pharmacological screening on multiple grounds: (1) it carries **`3` ChEMBL structural alerts** (`BMS:sulfonyl_heteroatom`, `Dundee:phthalimide`, `MLSMR:Hetero_hetero`) flagging its reactive `N-O-SO2-Ar` leaving group; and (2) it is a documented **mechanism-based irreversible covalent inactivator of human neutrophil (leukocyte) elastase (`CHEMBL248`, `Kobs/[I] = 1580.0 M^-1 s^-1`, `PMID 2738894`)**, within a series that also inactivates chymotrypsin and cathepsin G (`4` cousins `72.0%–76.1%`, `1110–1648 M^-1 s^-1`). Nonspecific covalent serine-protease/hydrolase inactivation is unacceptable for chronic preventative anti-aging therapy.

---

## 2. Physicochemical & Structural Profile
Verified from ChEMBL (`CHEMBL42679`):
- **Formula / MW:** `C21H17NO5S` / `395.44 Da` (`28` heavy atoms; `max_tanimoto = 0.1319` vs. known CD38 actives).
- **Drug-Likeness & Polarity:** `QED = 0.6204` (`0.62` ChEMBL weighted), `ALogP = 3.08`, `PSA = 80.75 Å²`, `HBD = 0`, `HBA = 5`, `RTB = 5`, `3` aromatic rings, `0` Ro5 violations.
- **Structural Alerts (`3`):** `BMS:sulfonyl_heteroatom` (reactive sulfonyloxy heteroatom leaving group), `Dundee:phthalimide` (cyclic dione core), and `MLSMR:Hetero_hetero` (labile `N-O` bond). `0` mechanisms, `0` drug warnings.

---

## 3. ChEMBL, Cousin Series & Literature Evidence
- **Direct Bioactivity (`CHEMBL42679`, `1` record, `CHEMBL1124533`, `PMID 2738894`, *J Med Chem* 1989):** Mechanism-based covalent inactivation of **human neutrophil elastase (`CHEMBL248`)** with second-order inactivation rate **`Kobs/[I] = 1580.0 M^-1 s^-1`** (`CHEMBL705710`). Per `PMID 2738894`, these 3-substituted N-hydroxysuccinimide sulfonates act as mechanism-based serine-protease inactivators (Lossen-type reactive electrophiles), with series members also efficiently inactivating chymotrypsin and human leukocyte cathepsin G.
- **Close Cousins (`sim70_count = 5`, `4` cousins, all `PMID 2738894`):**
  - `CHEMBL41509` (`76.1%`): elastase `Kobs/[I] = 1171.0 M^-1 s^-1`
  - `CHEMBL40984` (`73.5%`): elastase `Kobs/[I] = 1110.0 M^-1 s^-1`
  - `CHEMBL38667` (`72.0%`): elastase `Kobs/[I] = 1608.0 M^-1 s^-1`
  - `CHEMBL42006` (`72.0%`): elastase `Kobs/[I] = 1648.0 M^-1 s^-1`
- **Gaps:** `0` CD38 (`CHEMBL4660`) records; `PubChem PUG REST` returned `HTTP 503` during the audit window.

---

## 4. CD38 Pocket Engagement & Clinical Safety Verdict
- **Docking & MD:** Vina consensus **`-10.675 kcal/mol`** (`4XJT`: `-10.81`; `4XJS`: `-10.541`), `7` contacts (`2` polar: `ASP155_A`, `ASP156_A`, `GLU146_A`, `LYS129_A`, `NA7402_A`, `THR221_A`, `TRP125_A`, `TRP189_A`, `VAL185_A`), **`STABLE_BINDER`** MD (`1.195 Å`, `-21.39 kcal/mol`).
- **Geriatric/Preventative Safety Assessment:** **REJECTED_CLINICAL_SAFETY.** Irreversible covalent inactivation of host serine proteases (`Kobs/[I] = 1580 M^-1 s^-1`), `3` reactive warhead alerts (`sulfonyl_heteroatom`, `phthalimide`, `Hetero_hetero`), and nonspecific protein acylation/haptenization risk preclude chronic anti-aging administration.