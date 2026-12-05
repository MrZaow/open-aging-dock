# Primary Audit Dossier: `nlrp3_CHEMBL105812` (`CHEMBL105812`)

## 1. Verdict & Executive Summary
- **Verdict**: `REJECTED_CLINICAL_SAFETY`
- **One-line summary**: Known potent serotonergic `5-HT3` receptor ligand (`Ki = 23.1 nM`, PMID `12951088`) from a benzimidazole-arylpiperazine series with widespread `10-62 nM` `5-HT3`/`5-HT1A` activity across `>=70%` analogs.

## 2. Candidate & Target Context (NLRP3 — `CHEMBL1741208`)
- **Target**: Human NACHT, LRR and PYD domains-containing protein 3 (`NLRP3`, UniProt `Q96P20`, ChEMBL `CHEMBL1741208`, Inflammaging pillar).
- **Candidate ID**: `CHEMBL105812` | **SMILES**: `O=C(NC1CN2CCC1CC2)c1cccc2[nH]c(CN3CCN(c4ccccc4)CC3)nc12` | **InChIKey**: `VFTSEFLBACBUKF-UHFFFAOYSA-N` | **PubChem CID**: `44337641`.
- **Docking & Benchmark**: Consensus score **`-9.921 kcal/mol`** passes the target PEARL cutoff (`-9.24 kcal/mol`; AUROC `0.7192`, EF10 `1.97`). Individual scores: `7ALV` (`2.84 Å`, `ADP702_A`) = **`-9.945 kcal/mol`**; `7PZC` (`3.9 Å`, `ADP1101_A`) = **`-9.896 kcal/mol`** (excellent inter-conformation consistency, spread `0.049 kcal/mol`).
- **Binding Pocket & MD**: `12` pocket contacts (`1` polar) across `ALA227_A`, `ALA228_A`, `ARG578_A`, `GLU629_A`, `ILE411_A`, `LEU628_A`, `PHE410_A`, `PHE575_A`, `THR439_A`, and `TYR443_A`. GPU MD classifies it as **`STABLE_BINDER`** (`RMSD = 1.238 Å`, MD interaction energy `-57.85 kcal/mol`). Novelty vs known NLRP3 actives is high (`max_tanimoto = 0.1807`).

## 3. Physicochemical & Structural Alert Profile
- **ChEMBL Properties**: `MW = 444.58`, `ALogP = 2.71`, `TPSA = 67.50 Å²`, `HBA = 5`, `HBD = 2`, `RotBonds = 5`, `QED = 0.6335`, **`0` Ro5 violations**. PubChem confirms `C26H32N6O`, `XLogP = 2.9`, `TPSA = 67.5 Å²`.
- **Structural Alerts**: `0` ChEMBL structural alerts flagged.
- **Pharmacophore Assessment**: Combines a basic quinuclidine amide (`1-azabicyclo[2.2.2]octan-3-yl`) with a `2-[(4-phenylpiperazin-1-yl)methyl]-1H-benzimidazole-4-carboxamide` core — a classic CNS/serotonergic receptor recognition motif rather than an NLRP3 sulfonylurea/diarylsulfonylurea or Walker-A/NACHT selective chemotype.

## 4. Live Literature, Bioassay & Off-Target Findings
- **Direct Primary Off-Target (<100 nM)**: In *Bioorg. Med. Chem. Lett.* (2003, doc `CHEMBL1136226`, PMID `12951088`, *"Design and synthesis of new benzimidazole-arylpiperazine derivatives acting as mixed 5-HT1A/5-HT3 ligands"*), `CHEMBL105812` exhibits:
  - **Serotonin 3 (`5-HT3`) receptor (`CHEMBL2094116`)**: **`Ki = 23.1 nM`** (`pChEMBL = 7.64`) by `[3H]-LY 278584` displacement in rat cerebral cortex membranes.
  - **Serotonin 1A (`5-HT1A`) receptor (`CHEMBL273`)**: `Ki > 1000.0 nM` (`[3H]8-OH-DPAT` displacement in rat cerebral cortex membranes).
  - **PubChem BioAssay Confirmation**: Active in confirmatory `AID 5873` against `P35563` and `Q9JJ16` (`Ki = 0.0231 uM`, PMID `12951088`).
- **Cousin SAR (>=70% Similarity)**: All 10 nearest ChEMBL analogs (`72.6%–84.6%` Tanimoto similarity) from `CHEMBL1136226` confirm potent serotonergic pharmacology across the scaffold:
  - `CHEMBL320055` (`84.6%` sim): `5-HT3 Ki = 18.3 nM` (`pChEMBL = 7.74`), `5-HT1A Ki > 10000 nM`.
  - `CHEMBL110495` (`75.7%` sim): `5-HT3 Ki = 10.3 nM` (`pChEMBL = 7.99`), `5-HT1A Ki = 149.8 nM`.
  - `CHEMBL110229` (`79.7%` sim): `5-HT3 Ki = 23.9 nM`.
  - `CHEMBL320346` (`76.1%` sim): `5-HT3 Ki = 24.0 nM`, `5-HT1A Ki = 467.1 nM`.
  - `CHEMBL110216` (`74.6%` sim): `5-HT1A Ki = 18.0 nM` (`pChEMBL = 7.75`) and `5-HT3 Ki = 27.2 nM`.
  - `CHEMBL110877` (`72%` cluster): `5-HT3 Ki = 15.1 nM`, `5-HT1A Ki = 45.9 nM`.
- **Translational Safety Risk**: Unintended potent `5-HT3` modulation (`23.1 nM`) carries well-established gastrointestinal dysmotility (severe constipation/ileus), cardiac conduction/QT monitoring concerns in class, and CNS serotonergic perturbation, incompatible with chronic inflammaging prophylaxis without full scaffold de-risking (removing the quinuclidine/arylpiperazine pharmacophore).

## 5. Audit Conclusion
Although `CHEMBL105812` shows clean Ro5 metrics (`ALogP 2.71`), strong docking (`-9.921 kcal/mol`), and tight MD stability (`1.238 Å`, `-57.85 kcal/mol`), it is a confirmed **`23.1 nM` `5-HT3` receptor ligand** (`PMID 12951088`) inside a dedicated mixed `5-HT1A`/`5-HT3` CNS series. Because sub-100 nM primary serotonergic pharmacology precludes direct repurposing for NLRP3, it is rejected.