## Tier 1 Scientific Audit: Butylphthalide (`BROAD_00859`) vs. NNMT (`CHEMBL2346486` / UniProt `P40261`)

### 1. Executive Verdict & Regimen Classification
- **Verdict:** `UNCERTAIN_NEEDS_DATA`
- **Regimen Fit:** **`CHRONIC_DAILY_CANDIDATE`** *(with periodic hepatic transaminase monitoring; requires experimental NNMT biochemical validation before progression)*

DL-3-n-butylphthalide (NBP) is a clinically launched neuroprotective drug in China (NMPA-approved since 2004 for acute ischemic stroke; `PMID:41571363`) with demonstrated 12-month oral daily tolerability (`200 mg` TID in spinocerebellar ataxia type 3, `PMID:42742595`). While its computational docking/MD metrics against **Nicotinamide N-methyltransferase (NNMT)** are superficially attractive and completely novel, critical translational uncertainties—namely **zero experimental NNMT inhibition (`IC50`/`Ki`) data**, minimal polar pharmacophore complementarity (**1 polar contact** on a `190.24 Da` hydrophobic lactone), and **extensive first-pass CYP metabolism** where circulating metabolites exceed parent plasma AUC by up to ~10-fold—require experimental enzymatic and unbound-PK resolution.

---

### 2. Identity, Stereochemistry & Commercial/Regulatory Status
- **Compound:** Butylphthalide (`BROAD_00859`; PubChem `CID:61361`; `CAS 6066-49-5`; `FEMA No. 3334`)
- **Physicochemical Profile:** `MW = 190.24 Da`, `XLogP = 2.8`, `RotatableBondCount = 3`, `QED = 0.6845`
- **Stereochemical Disambiguation (ChEMBL):**
  - Exact task SMILES (`CCCC[C@H]1OC(=O)c2ccccc21`): **`CHEMBL249818`** *(R-enantiomer, `max_phase: None`)*.
  - Clinically launched racemate: **`CHEMBL248594`** (`RAC-3-N-BUTYLPHTHALIDE`, `max_phase: 3.0` in ChEMBL; launched Rx in China).
  - S-enantiomer (L-NBP): **`CHEMBL250205`** (`(3S)-BUTYLPHTHALIDE`).
- **Regulatory & Commercial Availability:** Naturally occurring in celery seed oil and registered as a flavoring agent (`FEMA No. 3334`), though not an FDA-approved Rx or OTC drug in the US (holds US FDA Orphan Drug designation for ALS; certain synthetic flavoring authorizations were phased out by the FDA). Commercially available as a prescription medication in China (`NMPA`/`CFDA`) and active in Phase 2–4 trials for chronic CNS/vascular indications (`NCT07518810`, `NCT07193277`, `NCT02905565`, `NCT04091412`, `NCT07528456`).

---

### 3. Structural Binding & PubMed/ChEMBL Novelty
- **PubMed Novelty:** **0 hits** linking `butylphthalide` to `NNMT` or `nicotinamide N-methyltransferase` (`pubmed_novelty: []` and independent PubMed/EuropePMC search). Although NBP mitigates cognitive decline in accelerated-aging models via mitochondrial/antioxidant/BDNF pathways and NNMT drives NAD+ depletion and cellular senescence, direct NNMT targeting by NBP is unreported.
- **Tanimoto Novelty:** `max_tanimoto = 0.1236` vs. known NNMT ligands (structurally distinct lactone scaffold).
- **Docking & MD Profile:**
  - Consensus docking score: **-8.825 kcal/mol** (`conf1 = -8.712 kcal/mol`, `conf2 = -8.937 kcal/mol`, corresponding to a theoretical ~$340\text{ nM}$ $K_d$), with MD classification **`STABLE_BINDER`** (`RMSD = 1.267 Å`, interaction energy `-26.39 kcal/mol`).
  - **Binding Caveat:** Forms **12 total contacts** across pocket residues (`TYR20_A`, `LEU164_A`, `ASP167_A`, `ALA168_A`, `ALA198_A`, `SER201_A`, `TYR204_A`, `SER213_A`, `ALA247_A`, `ASN249_A`), but **only 1 polar contact**. For a small (`190.24 Da`), lipophilic (`XLogP 2.8`) bicyclic lactone, non-specific hydrophobic burial can inflate docking scores relative to true enzymatic `IC50`/`Ki`.
- **ChEMBL Off-Target Pharmacology:**
  - `CHEMBL249818` (9 activities): potent platelet aggregation inhibition (`CHEMBL4296519`, `IC50 = 420.0 nM` and `700.0 nM`, `CHEMBL5584223`), weak plasma `IE50 = 13.25–94.72 uM/L` (`CHEMBL613652`), and negligible SARS-CoV-2 polyprotein 1ab inhibition (`15.54%`, `CHEMBL4523582`).
  - `CHEMBL248594` (128 activities): weak aorta relaxation (`CHEMBL613606`, `IC50 = 130,060 nM` / `~130 uM`), mouse `LD50 = 750.89 mg/kg` (`CHEMBL375`).
  - No ChEMBL bioactivity recorded against `CHEMBL2346486` (`P40261`).

---

### 4. Human Oral PK (%F, Metabolism, Unbound Cmax vs. Predicted Affinity)
- **Clinical Oral Dosing:** Standard chronic oral regimen is **200 mg TID** (`600 mg/day`; `PMID:42742595`, `PMID:43070071`), with single ascending L-NBP oral doses studied from **80–480 mg**.
- **Bioavailability (%F) & First-Pass Metabolism:** Oral bioavailability (`%F`) of raw NBP is **low/limited** due to high lipophilicity, poor aqueous solubility, and rapid first-pass hepatic/intestinal biotransformation (`PMID:42377822`, `PMID:41571363`, `PMID:38917098`). Absorption is rapid ($T_{\max} \approx 1\text{ h}$; terminal $t_{1/2} \approx 13\text{–}18\text{ h}$), but NBP is extensively oxidized by **CYP3A4, CYP2E1, CYP1A2**, and alcohol/aldehyde dehydrogenases. Consequently, circulating metabolites vastly exceed parent AUC: **10-hydroxy-NBP** (~10.3-fold parent AUC), **NBP-11-oic acid** (~4.1-fold), **3-hydroxy-NBP** (~2.9-fold), and **10-keto-NBP** (~1.6-fold).
- **Cmax vs. Predicted Affinity:** After a single **200 mg** oral dose in healthy humans, total parent `Cmax` reaches **~4.4 µmol/L** (~837 ng/mL). While parent plasma protein binding (`fu`) is not well quantified in public labels (major metabolites show ~78% binding for 3-OH-NBP [`fu ≈ 0.22`] and ~40% for 10-OH-NBP [`fu ≈ 0.60`]), estimated unbound parent `Cmax` (high-nanomolar to ~1 µM) briefly approaches the docking-predicted affinity (~`340 nM`). However, rapid first-pass clearance limits sustained parent exposure, making metabolite activity against NNMT a critical unknown.

---

### 5. Clinical Safety & Toxicology
- **Chronic Daily Human Tolerability:** In a 12-month randomized, double-blind, placebo-controlled SCA3 trial (`n = 116` mITT, oral NBP `200 mg` TID; `PMID:42742595`), overall AE rates did not differ significantly from placebo (`23.2%` [13/56] vs. `15.0%` [9/60], `P = 0.26`). Common AEs across trials are mild GI discomfort, headache, dizziness, and rare rash (0–2%).
- **DILI / Hepatotoxicity:** Transient ALT/AST elevations occur (~1.4–17% across stroke cohorts), high doses/frequency can induce hepatotoxicity (`PMID:42377822`), and trials exclude baseline transaminases `>3x ULN`; however, large real-world cohorts show no significant increase in acute DILI over controls.
- **hERG / Other Risks:** No clinically significant hERG / QT-prolongation cardiotoxicity signal; non-mutagenic/non-black-box. Antiplatelet activity (`IC50 = 420–700 nM`, `CHEMBL249818`) warrants bleeding caution if co-administered with anticoagulants/antiplatelets.

---

### 6. Recommended Next Experiments
1. Enzymatic human NNMT (`P40261`) `IC50`/`Ki` assay comparing `(R)`-NBP (`CHEMBL249818`), `(S)`-NBP (`CHEMBL250205`), racemic NBP (`CHEMBL248594`), and primary human metabolites (`10-OH-NBP`, `3-OH-NBP`, `NBP-11-oic acid`).
2. Experimental determination of parent human plasma protein binding (`fu`) and SAM/NAM competition kinetics to establish whether realistic unbound `Cmax`/`AUC` achieves target engagement.