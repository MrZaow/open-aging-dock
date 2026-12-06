# Scientific Audit Dossier: cd38_AI_DES_a1b5f4dd (`CD38-MORPH-QONE-03`)

**Target:** Human ADP-ribosyl cyclase/cyclic ADP-ribose hydrolase 1 (`CD38`, UniProt `P28907`, ChEMBL `CHEMBL4660`)  
**Candidate:** `CD38-MORPH-QONE-03` (`AI_DES_a1b5f4dd`) | Phase: `AI Design` (`@MrZaow`)  
**SMILES:** `O=C1c2ccc(O)cc2[C@@]23CCCC[C@H]2[C@@H]1N(C(=O)c1ccc2[nH]c(=O)ccc2c1)CC3`  
**Verdict:** **PROMISING_NOVEL**

---

## 1. Executive Summary
`CD38-MORPH-QONE-03` (`cd38_AI_DES_a1b5f4dd`) is a **genuinely novel de novo molecule** (`0` ChEMBL `>=70%` similarity neighbors; `PubChem CID = 0`; `0` PubMed/ClinicalTrials records) that achieves the **strongest and most consistent Vina docking score in this slice (`-11.399 kcal/mol` consensus; `4XJT`: `-11.541`, `4XJS`: `-11.258`, spread `0.283 kcal/mol`; `QED = 0.6173`)**. Engineered from parent `CHEMBL47488` (`KOR Ki = 780 nM`, `MOR Ki = 2.2 uM`, `ALogP = 5.44`, `PSA = 40.54 Å²`, `PMID 14695830`), `CD38-MORPH-QONE-03` **N-acylates the parent tertiary amine** with a polar **`2-oxo-1,2-dihydroquinoline-6-carbonyl`** group. This directly **abolishes the protonatable cationic nitrogen** required for opioid receptor (`Asp3.32`) and `hERG` binding while raising `TPSA` from `40.54` to `~90.5 Å²` (`HBD = 2`, `RTB = 1`). Key caveat: **`md_verdict = null`** (GPU MD stability and experimental `CD38`/`KOR`/`MOR`/`hERG` assays remain unmeasured).

---

## 2. Physicochemical, Novelty & Opioid-Removal Check
- **Exact Formula & Properties:** `C26H24N2O4`, `MW = 428.49 Da` (`32` heavy atoms), `HBD = 2` (phenol `-OH` + 2-quinolone `NH`), `HBA = 4`, `RTB = 1`, `TPSA ~ 90.5 Å²`, `QED = 0.6173`, `max_tanimoto = 0.1771` vs. known CD38 actives.
- **Database Novelty Verification:** Live ChEMBL `/similarity/<enc>/70.json` returns **`0` cousins (`>=70%`)** (text hit `CHEMBL5959317` is an unrelated `C24H29NO3` compound); PubChem Entrez `pccompound` returns **`0` CIDs**.
- **Parent `CHEMBL47488` Comparison & Liability Removal:**
  - Parent `CHEMBL47488` (`C27H27NO2`, `MW = 397.52 Da`, `ALogP = 5.44` [`1` Ro5 violation], `PSA = 40.54 Å²`, `MLSMR:Ketone` alert) carries `5` ChEMBL records (`PMID 14695830`, Zhang et al., *J. Med. Chem.* 2004): **`KOR` `Ki = 780 nM`**, **`MOR` `Ki = 2,200 nM`**, `DOR` `Ki > 10,000 nM`.
  - Converting the basic `N-naphthylmethyl` amine into a neutral tertiary **`N-acyl-2-quinolone`** amide eliminates the positive charge at physiological pH required for opioid/hERG pharmacophores and doubles polar surface area (`~90.5` vs. `40.54 Å²`), restricting BBB penetration. Note that the `10-ketomorphinan` ketone motif (`MLSMR:Ketone` on parent) is retained.

---

## 3. CD38 Pocket Engagement & Validation Plan
- **Docking (AutoDock Vina):** Consensus **`-11.399 kcal/mol`** (`4XJT`: `-11.541 kcal/mol`; `4XJS`: `-11.258 kcal/mol`), engaging `ASP155_A`, `GLU146_A`, `LYS129_A`, `NA7402_A`, `TRP125_A`, `TRP189_A`, `VAL185_A` (`7` contacts / `1` polar).
- **Verdict & Next Steps (`md_verdict = null`):** **PROMISING_NOVEL.** Priority de novo candidate pending: (1) explicit-solvent GPU MD (`md_verdict` currently `null`) and Boltz-2 co-folding to confirm H-bonding of the `2-quinolone` and phenol (`polar = 1` in Vina); (2) recombinant human `CD38` `IC50`; and (3) counter-screens on `KOR`, `MOR`, and `hERG` to verify opioid-liability clearance.