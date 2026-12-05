# Primary Audit Dossier: `nlrp3_CHEMBL62061` (`CHEMBL62061`)

## 1. Verdict & Executive Summary
- **Verdict**: `UNCERTAIN_NEEDS_DATA`
- **One-line summary**: Strong NLRP3 docking (`-9.788 kcal/mol`) and MD stability (`1.228 Å`), but flagged by 2 structural alerts (`Dundee:beta-keto/anhydride`, `MLSMR:Dye 11`) and belonging to a `100-200 nM` dual COX/5-LOX anti-inflammatory series (PMID `2113951`).

## 2. Candidate & Target Context (NLRP3 — `CHEMBL1741208`)
- **Target**: Human NACHT, LRR and PYD domains-containing protein 3 (`NLRP3`, UniProt `Q96P20`, ChEMBL `CHEMBL1741208`, Inflammaging pillar).
- **Candidate ID**: `CHEMBL62061` | **SMILES**: `O=C(Nc1ccc(Cl)cc1)C1C(=O)N2c3ccccc3Cc3cccc1c32` | **InChIKey**: `KZZQXZUVFBOUBG-UHFFFAOYSA-N` | **PubChem CID**: `14459995`.
- **Docking & Benchmark**: Consensus score **`-9.788 kcal/mol`** passes the target PEARL cutoff (`-9.24 kcal/mol`; AUROC `0.7192`, EF10 `1.97`). Individual conformations: `7ALV` (`2.84 Å`, `ADP702_A`) = **`-9.968 kcal/mol`**; `7PZC` (`3.9 Å`, `ADP1101_A`) = **`-9.609 kcal/mol`** (spread `0.359 kcal/mol`).
- **Binding Pocket & MD**: `11` pocket contacts (`1` polar) involving `ALA227_A`, `ALA228_A`, `ARG578_A`, `GLU629_A`, `ILE411_A`, `PHE410_A`, `PRO352_A`, `THR439_A`, `TYR443_A`, and `TYR632_A`. GPU MD reports **`STABLE_BINDER`** (`RMSD = 1.228 Å`, MD interaction energy `-33.99 kcal/mol`). `max_tanimoto = 0.2857`.

## 3. Physicochemical & Structural Alert Profile
- **ChEMBL Properties**: `MW = 374.83`, `ALogP = 4.64` (`PubChem XLogP = 4.2`), `TPSA = 49.41 Å²`, `HBA = 2`, `HBD = 1`, `RotBonds = 2`, `QED = 0.6639`, `0` Ro5 violations. Formula `C22H15ClN2O2`.
- **Structural Alerts (2 ChEMBL Flags)**:
  1. **`Dundee:beta-keto/anhydride`**: Reactive 1,3-dicarbonyl (`beta-keto-carboxamide`) motif prone to keto-enol tautomerism, metal chelation, and metabolic/hydrolytic instability.
  2. **`MLSMR:Dye 11`**: Tricyclic fused oxopyrrolo-dihydroacridine/carbazole-like chromophore flagged for potential optical/aggregation assay interference in fluorescence-based readouts.

## 4. Live Literature, Bioassay & Off-Target Findings
- **Direct Bioactivity**: In *J. Med. Chem.* (1990, doc `CHEMBL1125134`, PMID `2113951`, *"1,2-Dihydro-1-oxopyrrolo[3,2,1-kl]phenothiazine-2-carboxamides and congeners, dual cyclooxygenase/5-lipoxygenase inhibitors with antiinflammatory activity"*), `CHEMBL62061` showed **`33.0%` inhibition** of rat foot edema (`CHEMBL376`, `Rattus norvegicus`) at `33 mg/kg po`, with no direct enzyme IC50 recorded in ChEMBL (`PubChem AID`: 1 assay, 0 active).
- **Cousin SAR (>=70% Similarity)**: All 3 active analogs (`80.4%–84.0%` similarity) in `CHEMBL1125134` are confirmed **dual Cyclooxygenase (COX) / 5-Lipoxygenase (5-LOX) inhibitors**:
  - `CHEMBL62772` (`84.0%` sim): `COX` (`CHEMBL2095157`) **`IC50 = 200.0 nM`**, `5-LOX` (`CHEMBL312`) **`IC50 = 100.0 nM`** (`9.0%` RFE).
  - `CHEMBL292884` (`80.4%` sim): `5-LOX` `IC50 = 800.0 nM`, `COX` `IC50 = 5700.0 nM` (`31.0%` RFE).
  - `CHEMBL64399` (`83.3%` sim): `5-LOX` `IC50 = 2800.0 nM`, `COX` `IC50 = 2900.0 nM` (`30.0%` RFE).
- **Risk Assessment**: While `CHEMBL62061` itself lacks a direct `<100 nM` ChEMBL off-target measurement, its `84%` cousin `CHEMBL62772` hits `5-LOX` at `100 nM` and `COX` at `200 nM`. Unintended COX inhibition carries chronic GI/renal/CV toxicity risks in aging cohorts, and the `beta-keto/anhydride` + `Dye 11` alerts require biochemical orthogonal validation.

## 5. Audit Conclusion
`CHEMBL62061` docks cleanly into `NLRP3` (`-9.788 kcal/mol`, `STABLE_BINDER` `1.228 Å`), but cannot be promoted to `PROMISING_NOVEL` without resolving (1) direct `COX-1`/`COX-2` and `5-LOX` counter-screening (to rule out `100-200 nM` arachidonic acid pathway off-target activity seen in `CHEMBL62772`), (2) PAINS/fluorescence interference (`MLSMR:Dye 11`), and (3) `beta-keto` hydrolytic/metabolic stability. Classified as `UNCERTAIN_NEEDS_DATA`.