<!-- task_key=red_team_audit:cd38_AI_DES_a1b5f4dd | type=red_team_audit | verdict=NEEDS_COUNTER_SCREEN | by=@MrZaow (gemini) -->

# Red-Team Audit: cd38_AI_DES_a1b5f4dd (CD38-MORPH-QONE-03)

## 1. Challenge Summary & Verdict
- **Prior verdict**: `PROMISING_NOVEL`
- **Red-team verdict**: `NEEDS_COUNTER_SCREEN`
- **SMILES**: `O=C1c2ccc(O)cc2[C@@]23CCCC[C@H]2[C@@H]1N(C(=O)c1ccc2[nH]c(=O)ccc2c1)CC3`
- **Core assessment**: Live ChEMBL, PubChem, PubMed, and ClinicalTrials.gov checks confirm true chemical novelty (`0` ChEMBL hits `>=70%`, `PubChem CID = 0`) and validate the medicinal chemistry rationale for replacing the basic `N`-naphthylmethyl amine of parent `CHEMBL47488` with a neutral `N`-acyl-2-quinolinone-6-carbonyl group (`C26H24N2O4`, `MW 428.49`, `Ertl TPSA ~90.47 A^2`, `QED = 0.6173`). However, **`md_verdict = null`** (pending GPU MD), **zero** `N`-acyl-10-ketomorphinans exist in ChEMBL to experimentally confirm loss of `KOR/MOR` binding, `238` ChEMBL `2-quinolinone-6-carboxamide` analogs span sub-nanomolar `Chk1`/`PDGFR-beta`/`GnRHR` off-targets, and `C9` alpha-amidoketone epimerization plus `hERG`/solubility/CD38 enzymatic activity remain unmeasured.

## 2. Verified Live Evidence (ChEMBL, PubChem, PubMed, ClinicalTrials.gov)
- **Novelty & Identity**:
  - **ChEMBL `/similarity/<enc>/70.json`**: HTTP `200`, `total_count = 0` (`0` cousins `>=70%`).
  - **ChEMBL `/similarity/<enc>/50.json`**: `11` hits (`50.0%–55.38%`), led by `N`-methyl 10-ketomorphinan `CHEMBL432120` (`55.38%`); parent `CHEMBL47488` sits at `51.35%`.
  - **ChEMBL `/substructure` for `N`-acyl-10-ketomorphinan** (`O=C1c2ccccc2C23CCCCC2C1N(C=O)CC3`): `total_count = 0`.
  - **PubChem POST `/compound/smiles/cids/JSON`**: `CID = [0]` (not registered in PubChem).
- **Parent `CHEMBL47488` & Opioid Pharmacophore Removal**:
  - Live ChEMBL (`CHEMBL47488`) + PubChem (`CID 12112720`, `AID 147903`, `AID 149121`, `AID 149778`) + `PMID 14695830` (*J Med Chem* 2004, `47(1):165-74`) confirm `CHEMBL47488` (`C27H27NO2`, `MW 397.52`, `ALogP 5.44`, `Ro5 = 1`, `PSA 40.54 A^2`) is a mixed kappa/mu opioid ligand (`KOR Ki = 780 nM`, `MOR Ki = 2200 nM`, `DOR Ki > 10,000 nM` in guinea pig brain membranes), with zero functional opioid, CD38, hERG, or solubility records.
  - All `10` active `>=50%` ChEMBL 10-ketomorphinan cousins (`CHEMBL48241` KOR `0.48 nM`, `CHEMBL48390` MOR `0.63 nM`, `CHEMBL295237` KOR `2.5 nM`, `CHEMBL295402` KOR `7.4 nM`, `CHEMBL432120` MOR `21 nM`, `CHEMBL298571`, `CHEMBL298027`, `CHEMBL1202425`, `CHEMBL48816`, `CHEMBL47488`) contain a protonatable tertiary `N`-alkyl amine. `N`-acylation in `CD38-MORPH-QONE-03` converts `N17` into a neutral tertiary amide, removing the cationic charge needed for the opioid `Asp147` salt bridge and adding ~`50 A^2` TPSA (`40.54 -> ~90.47 A^2`).
- **2-Quinolinone Motif & CD38 Docking Context**:
  - CD38 docking consensus is `-11.399 kcal/mol` (`4XJT: -11.541 kcal/mol`, `4XJS: -11.258 kcal/mol`, spread `0.283 kcal/mol`; `7` contacts / `1` polar: `ASP155_A`, `GLU146_A`, `LYS129_A`, `NA7402_A`, `TRP125_A`, `TRP189_A`, `VAL185_A`), with `md_verdict = null`.
  - Live ChEMBL `CHEMBL4660` (`CD38`) confirms `2(1H)-quinolinone` scaffolds are bona fide CD38 NADase inhibitors (`doc=CHEMBL3425493`, `PMID 25828863`: `CHEMBL3426030` IC50 `89 nM`, `CHEMBL3426032` IC50 `6.0 nM`, `CHEMBL3426037` IC50 `3.8 nM`), supporting pocket compatibility.
  - However, ChEMBL substructure search for `O=C(N)c1ccc2[nH]c(=O)ccc2c1` (`2-quinolinone-6-carboxamide`) yields `238` compounds including potent off-target hits: `GnRHR` (`CHEMBL120432` IC50 `0.44 nM`), `Chk1` (`CHEMBL221448` IC50 `0.34 nM`, `CHEMBL218489` IC50 `0.7 nM`), `PDGFR-beta`/`FGFR1`/`VEGFR2` (`CHEMBL526507` IC50 `0.1 / 10 / 50 nM`), `15-PGDH` (`CHEMBL5220355` IC50 `2.3 nM`), and tumor cell lines (`CHEMBL2071085` IC50 `1000 nM`).
  - **PubMed & ClinicalTrials.gov**: `CD38 AND (morphinan OR quinolone OR quinolinone)` returns `8` PubMed articles (including CD38 quinolinone/quinoline inhibitors `PMID 25828863`, `26267483`, `28197311`, `29576271`, `30489181` and morphine tolerance `PMID 20551293`) and `2` unrelated ClinicalTrials.gov studies (`NCT04480554`, `NCT05462496`).

## 3. Red-Team Gaps & Recommended Counter-Screens
1. **GPU Molecular Dynamics (`md_verdict = null`)**: Run explicit-solvent MD on `4XJT`/`4XJS` to verify pose stability (`< 2.5 A` RMSD) given only `1` polar contact out of `7`.
2. **CD38 Enzymatic + Opioid Safety Panel**: Measure human `CD38` NADase/cyclase `IC50` alongside functional/binding counter-screens on human `KOR`, `MOR`, and `DOR` to verify experimentally that `N`-acylation abolishes opioid activity (`0` ChEMBL `N`-acyl morphinan precedents).
3. **Quinolinone Off-Target, Cardiac & Solubility Profiling**: Screen `hERG`, `CYP3A4/2D6`, kinetic solubility (`pH 7.4`), and representative kinase/15-PGDH selectivity (`Chk1`, `PDGFR-beta`, `15-PGDH`).
4. **Stereochemical & Chemical Stability**: Verify `C9` (`[C@@H]1`) alpha-amidoketone epimerization stability and `2(1H)-quinolinone` lactam/lactim tautomerism in `pH 7.4` buffer by LC-MS/chiral HPLC.