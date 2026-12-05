# Primary Audit Dossier: `nlrp3_CHEMBL114453` (`CHEMBL114453`)

## 1. Verdict & Executive Summary
- **Verdict**: `REJECTED_CLINICAL_SAFETY`
- **One-line summary**: Fails NLRP3 GPU MD (`UNSTABLE_EJECTED`, `RMSD = 4.589 Å`) AND is a potent dual CNS serotonergic ligand (`5-HT1A Ki = 8.3 nM`, agonist `EC50 = 37.0 nM`; `SERT Ki = 10.0 nM`; PMID `10576696`, `16220969`).

## 2. Candidate & Target Context (NLRP3 — `CHEMBL1741208`)
- **Target**: Human NACHT, LRR and PYD domains-containing protein 3 (`NLRP3`, UniProt `Q96P20`, ChEMBL `CHEMBL1741208`, Inflammaging pillar).
- **Candidate ID**: `CHEMBL114453` | **SMILES**: `OC(CCc1ccccc1)CN1CCC2(CC1)OCc1c2ccc2ccccc12` | **InChIKey**: `VDHDMUDOZMDKBK-UHFFFAOYSA-N` | **PubChem CID**: `10068815`.
- **Docking vs MD Discrepancy**: Static docking scores `-9.745 kcal/mol` (`-9.507` on `7ALV`, `-9.983` on `7PZC`), marginally clearing `-9.24 kcal/mol` (`9` contacts, `1` polar: `ALA227_A`, `ALA228_A`, `ARG578_A`, `ASP662_A`, `ILE411_A`, `PHE575_A`, `THR439_A`, `TYR443_A`, `TYR632_A`). However, dynamic simulation completely fails: **`UNSTABLE_EJECTED`** with **`md_rmsd_mean_A = 4.589 Å`** (`md_interaction_kcal = -34.51 kcal/mol`), demonstrating ligand ejection from the pocket.

## 3. Physicochemical & Structural Alert Profile
- **ChEMBL Properties**: `MW = 387.52`, `ALogP = 4.65` (`PubChem XLogP = 4.5`), `TPSA = 32.70 Å²`, `HBA = 3`, `HBD = 1`, `RotBonds = 5`, `QED = 0.6914`, `0` Ro5 violations. Formula `C26H29NO2`.
- **Structural Alerts**: `0` ChEMBL structural alerts.
- **CNS/PK Profile**: Low `TPSA` (`32.70 Å²`), `ALogP 4.65`, basic tertiary piperidine amine, and confirmed oral bioavailability (`F = 65.0%`, `CHEMBL1140446`) confer high blood-brain barrier permeability — compounding its CNS serotonergic off-target liability.

## 4. Live Literature, Bioassay & Off-Target Findings
- **Sub-10 nM Dual CNS Off-Target Pharmacology**: In *Bioorg. Med. Chem. Lett.* (1999, doc `CHEMBL1131886`, PMID `10576696`, *"Parallel synthesis of 3-aryloxy-2-propanolamines and evaluation as dual affinity 5-HT(1A) and 5-HT re-uptake ligands"*) and *J. Med. Chem.* (2005, doc `CHEMBL1140446`, PMID `16220969`, *"Designed multiple ligands. An emerging drug discovery paradigm"*), `CHEMBL114453` is an orally bioavailable (`F = 65.0%`) dual **5-HT1A full/partial agonist + SERT inhibitor**:
  - **Human `5-HT1A` receptor (`CHEMBL214`)**: **`Ki = 8.3 nM`** (`pChEMBL = 8.08`, `[3H]-5-HT` displacement in HeLa cells), functional **`EC50 = 37.0 nM`** (`pChEMBL = 7.43`, `[35S]-GTPgammaS`, **`Efficacy = 87.0%`**).
  - **Serotonin transporter (`SERT`, `CHEMBL313` rat / `CHEMBL228` human)**: **`Ki = 10.0 nM`** (`pChEMBL = 8.00`, `[3H]-citalopram` displacement).
  - **PubChem BioAssay Confirmation**: `5` active confirmatory bioassays (`AID 3517`, `3840`, `187171`, `254277`, `254286`, UniProt `P08908`, `P31652`, `P31645`).
- **Cousin SAR (>=70% Similarity)**: Nearest analogs `CHEMBL114452` (`74.1%` sim) and `CHEMBL326751` (`70.7%` sim) are even more potent (`5-HT1A Ki = 2.2 nM` / `1.1 nM`, `EC50 = 31.0 nM` / `1.2 nM`, `SERT Ki = 83.0 nM` / `50.0 nM`).
- **Clinical Safety Hazard**: Dual `8.3 nM` 5-HT1A agonism + `10.0 nM` SERT blockade in an orally bioavailable (`F = 65%`), brain-penetrant (`TPSA 32.7 Å²`) molecule poses severe serotonin toxicity / CNS adverse-event risks, especially in elderly patients on SSRIs/SNRIs/MAOIs.

## 5. Audit Conclusion
`CHEMBL114453` is disqualified on both computational and pharmacological grounds: (1) it is **`UNSTABLE_EJECTED`** (`RMSD 4.589 Å`) in NLRP3 MD, and (2) it is an orally bioavailable (`F = 65%`) **`8.3 nM` 5-HT1A agonist / `10.0 nM` SERT inhibitor** (PMID `10576696`, `16220969`). Immediate rejection (`REJECTED_CLINICAL_SAFETY`).