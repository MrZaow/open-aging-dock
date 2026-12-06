# Scientific Audit Dossier: nlrp3_BROAD_04396 (`tivantinib`)

**Target:** Human NACHT, LRR and PYD domains-containing protein 3 (`NLRP3`, UniProt `Q96P20`, ChEMBL `CHEMBL1741208`)  
**Candidate:** `tivantinib` (`ARQ 197`, `BROAD_04396` -> `CHEMBL2103882` / `CHEMBL4785734`) | Phase: `Phase 3` (`BroadHub`)  
**SMILES:** `O=C1NC(=O)[C@@H](c2cn3c4c(cccc24)CCC3)[C@@H]1c1c[nH]c2ccccc12` | **InChIKey (ChEMBL2103882):** `UCEQXRCJXIVODC-PMACEKPBSA-N`  
**Verdict:** **REJECTED_CLINICAL_SAFETY**

---

## 1. Executive Summary
`tivantinib` (`BROAD_04396`, `CHEMBL2103882`, `max_phase = 3.0`) achieves **`-10.972 kcal/mol`** consensus in NLRP3 Vina docking (`7ALV`: **`-10.702 kcal/mol`**, `7PZC`: **`-11.242 kcal/mol`**, `14` contacts / `3` polar; MD pending `null`). Crucially, literature audit reveals that tivantinib is **already published as a direct NLRP3 ATPase inhibitor** (`PMID 36843841`, *iScience* 2023), demonstrating it is **not novel** for NLRP3. More decisively under the geriatric safety filter, tivantinib is an **antimitotic / cytotoxic Phase 3 oncology drug** with sub-100 nM mitochondrial off-target binding (**`OPA1 Kd = 17.0 nM`**, `PMID 29191878`), **tubulin polymerization inhibition (`EC50 < 1000 nM`**, `PMID 28280261`), **`c-Met` inhibition (`Ki = 335–355 nM`)**, and **potent cancer-cell cytotoxicity (`IC50 = 300–600 nM`)**, alongside terminated Phase 3 oncology trials (`NCT01244191`, `NCT01377376`). **REJECTED_CLINICAL_SAFETY** is assigned due to unacceptable cytotoxic, antimitotic, and mitochondrial toxicity for chronic preventative anti-aging use.

---

## 2. Physicochemical & Structural Profile
Verified from ChEMBL (`CHEMBL2103882`; `sim95` also matched stereoisomer `CHEMBL4785734`, InChIKey `UCEQXRCJXIVODC-WOJBJXKFSA-N`):
- **Formula / MW:** `C23H19N3O2` / `369.42 Da` (`28` heavy atoms; `max_tanimoto = 0.1744` vs. known NLRP3 actives).
- **Drug-Likeness & Polarity:** `QED = 0.5304` (`0.53` ChEMBL weighted), `ALogP = 3.59`, `PSA = 66.89 Å²`, `HBD = 2`, `HBA = 3`, `RTB = 2`, `4` aromatic rings, `0` Ro5 violations.
- **Structural Alerts (`1`) & Mechanism:** `Dundee:phthalimide` (2,5-pyrrolidinedione core). ChEMBL MoA: `Hepatocyte growth factor receptor inhibitor` (`CHEMBL3717`).

---

## 3. ChEMBL, ClinicalTrials.gov & Literature Evidence
- **Already Published Direct NLRP3 Inhibitor (`PMID 36843841`, *iScience* 2023):** *"Tivantinib alleviates inflammatory diseases by directly targeting NLRP3"* shows tivantinib directly inhibits NLRP3 ATPase activity and canonical/non-canonical inflammasome assembly in vitro and in murine LPS, MSU, ConA, and EAE models.
- **ChEMBL (`CHEMBL2103882`, `306` records; `CHEMBL4785734` `2` inactive SARS-CoV-2 rows):**
  - **Mitochondrial & Non-Kinase Off-Targets (`PMID 29191878`, *Science* 2017):** **`OPA1` (Dynamin-like GTPase, `CHEMBL4105705`) `Kd = 17.0 nM`** (`<100 nM` threshold); **`Heme oxygenase 2` (`CHEMBL2546`) `Kd = 119.0 nM`**; **`eIF5B` (`CHEMBL4105852`) `Kd = 232.0 nM`**.
  - **Antimitotic / Tubulin & Cytotoxicity:** Inhibits porcine brain **tubulin polymerization (`EC50 < 1000 nM`**, `PMID 28280261`, *Nat Rev Drug Discov* 2017) and kills human tumor lines (`NCI-H441 IC50 = 300.0 nM`, `MKN-45 580.0 nM`, `A549 590.0 nM`, `NCI-H460 600.0 nM`, `PMID 37262349`).
  - **`c-Met` (`CHEMBL3717`):** `Km = 35.5 nM`, `Ki = 335.0–355.0 nM`, `IC50 = 360.0 nM`, `Kd = 511.0 nM` (`PMID 26717201`, `35312319`, `38477575`).
  - **PubMed & PubChem:** `208` PubMed articles; `PubChem PUG REST` returned `HTTP 503` during the audit window.
- **ClinicalTrials.gov (`4` Phase 3 + Phase 1/2 oncology trials):** Phase 3 NSCLC (`NCT01244191`, `NCT01377376`, **TERMINATED**), Phase 3 HCC (`NCT01755767`, `NCT02029157`, **COMPLETED**), QTc study (`NCT01699061`), and Phase 1/2 oncology trials (`NCT01611857`, `NCT01075048`, `NCT01861301`, `NCT00988741`).

---

## 4. NLRP3 Pocket Engagement & Geriatric Safety Verdict
- **Docking (AutoDock Vina):** Consensus **`-10.972 kcal/mol`** (`7ALV`: `-10.702`; `7PZC`: `-11.242`), beating the `-9.24 kcal/mol` NLRP3 cutoff across `14` contacts (`3` polar): `ALA227_A`, `ALA228_A`, `ARG578_A`, `ASP662_A`, `GLU629_A`, `ILE411_A`, `ILE574_A`, `MET408_A`, `MET661_A`, `PHE575_A` (`MD = null`).
- **Safety Verdict:** **REJECTED_CLINICAL_SAFETY.** Although `PMID 36843841` validates direct NLRP3 ATPase binding, `17.0 nM` mitochondrial `OPA1` engagement, `<1 uM` tubulin destabilization, `300–600 nM` antiproliferative cytotoxicity, and oncology trial liabilities exclude tivantinib from chronic geroprotective therapy. Any medicinal chemistry follow-up must eliminate tubulin/`OPA1`/`c-Met` binding.