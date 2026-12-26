<!-- task_key=red_team_audit:nnmt_CHEMBL58164 | type=red_team_audit | verdict=DOWNGRADE_RISK | by=@MrZaow (gemini-flash) -->

# Red-Team Audit: `nnmt_CHEMBL58164` (`CHEMBL58164`)

## Executive Decision: `DOWNGRADE_RISK`
The prior `PROMISING_NOVEL` verdict rests on four flawed premises (**false PubMed novelty**, **undefined C2 stereochemistry**, **unvalidated docking vs. real 6.96 uM NMDA antagonism**, and **unverified catalog availability**). Do **not** spend GPU MD compute on the current racemic SMILES (`O=C1CC(C(=O)O)Nc2cccc(Cl)c21`) without resolving enantiomers and addressing cytosolic permeability and NMDA selectivity risks.

---

## 1. Novelty & Chemical Provenance Challenge
- **False "0 PubMed hits" claim:** Although free-text PubMed searches return 0 hits for `CHEMBL58164` or `LJWQVSYHJDFKQC-UHFFFAOYSA-N`, ChEMBL links `CHEMBL58164` directly to document `CHEMBL1126052` (**PMID `1534583`**, DOI `10.1021/jm00089a003`, Carling et al., *J. Med. Chem.* 1992: *"2-Carboxytetrahydroquinolines. Conformational and stereochemical requirements for antagonism of the glycine site on the NMDA receptor"*).
- **Kynurenic acid mimetic scaffold:** `CHEMBL58164` (`C10H8ClNO3`, MW `225.63`, `15` heavy atoms, `QED 0.76`, `PSA 66.40 A^2`, `alogP 1.79`, `ro3_pass = N`) is a 5-chloro-2,3-dihydrokynurenic acid / 4-oxo-1,2,3,4-tetrahydroquinoline-2-carboxylic acid analog explicitly synthesized for NMDA glycine-site antagonism, not a novel uncharacterized fragment.
- **Undefined stereocenter invalidates MD:** The SMILES contains an unspecified chiral center at C2 (`-CH(COOH)-NH-`). Because Carling et al. (`PMID 1534583`) demonstrated stereochemical sensitivity in 2-carboxytetrahydroquinolines and NNMT's catalytic pocket is chiral (`SAH301`, `TYR20`, `ASP167`, `ASP197`, `TYR204`), running MD on an undefined racemate will produce non-interpretable binding energetics.

---

## 2. Target Binding, PK Realism (%F & Unbound Cmax vs IC50), and Cellular Access
- **Docking vs. experimental potency gap:** The `-8.671 kcal/mol` consensus docking score relies on 6 polar contacts inside NNMT's conserved nicotinamide/SAH site (`PMID 21823666`), which routinely over-scores charged fragments. Actual NNMT biochemical IC50 is **unmeasured** (`0` NNMT records in ChEMBL).
- **Cytosolic permeability barrier:** NNMT is an intracellular cytosolic enzyme (`PMID 28291578`, `PMID 33453420`). At physiological pH 7.4, the C2 carboxylic acid is >99.9% ionized (anionic carboxylate). Unlike neutral/cationic membrane-permeable NNMT leads such as 5-amino-1MQ (`PMID 29155147`) or JBSNF-000088 (`PMID 29483571`), an anionic carboxylate faces poor passive membrane diffusion; intracellular unbound concentration (`[I]_u,cell`) may lag plasma unbound `Cmax` unless actively imported (e.g., via OAT/OATP).
- **Oral `%F` & metabolic liabilities:** While small carboxylic acids (`MW 225.63`) can absorb orally, they frequently suffer rapid renal clearance or acyl-glucuronidation (a class risk for idiosyncratic DILI). ChEMBL also flags **MLSMR Alert ID 1029** (`Ketone`, `[#6]-C(=O)-[#6]`), and 2,3-dihydro-4-oxoquinolines are prone to oxidative aromatization to planar kynurenic acid derivatives.

---

## 3. Off-Target, Chronic vs. Pulse Regimen, and Safety Analysis
- **NMDA selectivity inversion risk:** `CHEMBL58164` has a **measured** `IC50 = 6960.0 nM` (`6.96 uM`, `pChEMBL = 5.16`, assay `CHEMBL746728`) displacing `[3H]glycine` at rat cortical/hippocampal NMDA receptors (`CHEMBL1907608`). Other series members in `CHEMBL1126052` reach `200.0 nM` (`CHEMBL50267`) and `1210.0 nM` (`CHEMBL61298`). Until NNMT IC50 is measured below `<0.7 uM`, NMDA antagonism is **not** a weak off-target—it may be equal to or stronger than NNMT inhibition.
- **BBB & hERG:** The ionized carboxylate (`PSA 66.40 A^2`, `alogP 1.79`) reduces passive BBB penetration (mitigating central NMDA psychotomimetic/ataxic liability absent active transport) and predicts low intrinsic hERG blockade risk, though neither BBB transport nor hERG has been assayed (`0` clinical trials, `0` ChEMBL safety records).
- **On-target NNMT pharmacology (chronic vs. pulse):** NNMT consumes SAM and nicotinamide (`NAM`) to produce `1-MNA` and `SAH`, coupling NAD+ salvage with epigenetic methylation (`PMID 28291578`, `PMID 29483571`, `PMID 33453420`). Chronic high-dose hepatic/adipose NNMT suppression perturbs methyl-donor (`SAM/SAH`) and vitamin B3 homeostasis, making intermittent/pulse regimens and hepatotoxicity (DILI) monitoring prudent over unvalidated chronic exposure.

---

## 4. CAS / Vendor Access
- **Unverified commercial availability:** Despite `phase: "Catalog"` in the intake JSON, UniChem lookup for `LJWQVSYHJDFKQC-UHFFFAOYSA-N` returns **only** ChEMBL (`src_id: 1`, `CHEMBL58164`) and PubChem (`src_id: 22`, `CID 15168452`; note PubChem API returned HTTP 429 during audit). No ZINC, Enamine, MolPort, or SureChEMBL vendor/patent entries or CAS numbers (`molecule_synonyms: []`) were verified. Expect custom synthesis plus chiral resolution.

---

## 5. Gate Criteria Before Any Further Compute
1. **Do not launch GPU MD** on the achiral/racemic SMILES.
2. **Deprioritize in favor of neutral/cell-permeable NNMT scaffolds** unless custom synthesis is justified.
3. If retained, (a) enumerate and dock `(R)` vs `(S)` enantiomers separately, (b) verify commercial supply/CAS, and (c) run a biochemical + cellular `1-MNA` NNMT IC50 alongside a `[3H]glycine` NMDA counter-screen (`>100x` selectivity required).