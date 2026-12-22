# Primary Audit Dossier: BENTAMAPIMOD (`CHEMBL3545213`) vs. ROCK2 (`CHEMBL2973`)

## 1. Executive Summary & Regimen Classification
- **Verdict**: `UNCERTAIN_NEEDS_DATA`
- **Regimen Fit**: **`INTERMITTENT_PULSE_ONLY`** (unsuitable for `CHRONIC_DAILY_CANDIDATE` without resolved human PK/safety data, hERG/DILI profiling, and ROCK2 vs. JNK selectivity; not classified as `REJECTED_CLINICAL_SAFETY` because no human black-box, withdrawal, or confirmed severe organ toxicity has been reported).
- **Candidate**: Bentamapimod (AS602801 / PGL5001), `CHEMBL3545213`, PubChem `CID: 10195250`, CAS `848344-36-5` (verified).
- **Target**: Rho-associated protein kinase 2 (`ROCK2`, `CHEMBL2973`, UniProt `O75116`).
- **Docking & Structural Profile**: Consensus docking score `-10.095 kcal/mol` (`conf1: -9.976 kcal/mol`, `conf2: -10.213 kcal/mol`), `13` protein-ligand contacts (`1` polar; residues `ALA102_A`, `ALA119_A`, `ALA231_A`, `ARG100_A`, `ASP232_A`, `GLU140_A`, `GLU170_A`, `GLY101_A`, `ILE98_A`, `LEU123_A`), `max_tanimoto = 0.25` (chemically distinct from known ROCK2 binders), `QED = 0.4121`. Molecular dynamics validation (`md_verdict`, `md_rmsd_mean_A`, `md_interaction_kcal`) has not yet been performed (`null`).

---

## 2. PubMed Novelty & Target Evidence
- **ROCK2 Novelty**: Direct target novelty is **high**—zero PubMed publications (`pubmed_novelty = []` and 0/15 bentamapimod PubMed hits) or ChEMBL bioactivity records link bentamapimod to `ROCK2` (`CHEMBL2973`, UniProt `O75116`).
- **Aging & Related Literature**:
  - `PMID:41703392` (2026): Bentamapimod prevented RANKL-mediated osteoclastogenesis and ovariectomy-induced bone loss in mice via JNK inhibition, though it suppressed **both** bone resorption and bone formation.
  - `PMID:27027242` (2016) & `PMID:30194154` (2018): Investigated anti-cancer stem cell cytotoxicity and gap-junction suppression across pancreatic, lung, ovarian, and glioblastoma models.
  - `PMID:26335175` (2016) & `PMID:26654972` (2016): Demonstrated regression of endometriotic lesions in rodent xenografts (`10–30 mg/kg`) and baboons (`20 mg/kg/day` PO for 60 days).

---

## 3. ChEMBL Pharmacology & Off-Target Confounding
- **Primary Mechanism**: Bentamapimod is an ATP-competitive **pan-JNK (c-Jun N-terminal kinase) inhibitor** (`CHEMBL2096667`, `PMID:20855355`).
- **Verified ChEMBL Potency (`9` nM records)**:
  - `MAPK8` / JNK1 (`CHEMBL2276`): `IC50 = 80.0 nM` (`pChEMBL = 7.10`)
  - `MAPK9` / JNK2 (`CHEMBL4179`): `IC50 = 90.0 nM` (`pChEMBL = 7.05`)
  - `MAPK10` / JNK3 (`CHEMBL2637`): `IC50 = 230.0 nM` (`pChEMBL = 6.64`)
- **Critical Gap**: No biochemical `IC50` or `Ki` exists for `ROCK2` (`CHEMBL2973`). Because bentamapimod potently inhibits JNK1/2/3 at `80–230 nM`, any in vivo or cellular aging effect cannot be attributed to ROCK2 without direct ROCK2 enzymatic `Ki`/`IC50` testing and kinome-wide selectivity profiling.

---

## 4. Human PK, Oral Bioavailability (%F), and Unbound Cmax vs. Affinity
- **Physicochemical Properties**: MW `457.56 g/mol`, XLogP `3.3`, PSA `84.16 Å²`, HBD `0`, HBA `8`, rotatable bonds `7`.
- **Oral Bioavailability & Dosing**: Preclinical rodent PK reports oral bioavailability `F ≈ 50%` with high BBB penetration (~98% in animal models). In humans, Phase 2 trial `NCT01630252` (*PGL5001 Proof of Concept Study in Inflammatory Endometriosis*, completed, `n = 24`, 8–20 weeks + DMPA 150 mg) evaluated oral PGL5001 (reported up to `320 mg/day` as `160 mg BID`, `80 mg` tablet strength).
- **PK Data Gap**: `NCT01630252` has **no posted results** (`hasResults = false`), and human `%F`, plasma protein binding (`fu`), and unbound plasma `Cmax` are **unpublished**. Consequently, unbound human `Cmax` vs. predicted ROCK2 affinity cannot be verified, though clinical exposures would strongly engage JNK1/2/3 (`80–230 nM`).

---

## 5. Clinical Safety & Commercial Status
- **Safety Flags**: ChEMBL records `black_box_warning = 0` and `withdrawn_flag = False`. Short-term preclinical studies (`PMID:27027242`) reported selectivity over normal human fibroblasts, and Phase 2 endometriosis development (`NCT01630252`) was described in literature overviews as generally tolerated.
- **Safety Gaps**: Detailed human adverse event data from `NCT01630252` remain unpublished, and **hERG blockade, DILI, carcinogenicity, and long-term human toxicology data are missing**. Chronic daily pan-JNK inhibition (`80–230 nM`) plus observed suppression of bone formation (`PMID:41703392`) and cancer stem cell cytotoxicity (`PMID:27027242`) preclude `CHRONIC_DAILY_CANDIDATE` status; only `INTERMITTENT_PULSE_ONLY` evaluation is defensible pending safety/PK disclosure.
- **Commercial/OTC Availability**: CAS `848344-36-5` is **not** an approved drug and **not** available OTC; it is sold strictly as a research-grade chemical probe (e.g., Selleckchem, MedChemExpress, Adipogen).

---

## 6. Recommended Next Steps
1. Run `ROCK2` (`CHEMBL2973`) biochemical `IC50`/`Ki` assay vs. `MAPK8/9/10` selectivity panel.
2. Execute MD simulation (`>=100 ns`) to evaluate binding stability (`md_rmsd_mean_A`, `md_interaction_kcal`).
3. Measure human hepatocyte stability, plasma protein binding (`fu`), and `hERG` `IC50` before any translational aging work.