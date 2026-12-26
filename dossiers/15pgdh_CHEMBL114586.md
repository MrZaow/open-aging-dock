## Tier 1 Primary Audit: SEPIMOSTAT (`CHEMBL114586`) vs. 15-PGDH (`CHEMBL1293255`)

**Verdict & Regimen Classification:** `REJECTED_CLINICAL_SAFETY`  
**Regimen Fit:** `REJECTED_CLINICAL_SAFETY` (Discontinued Phase 2 serine protease inhibitor; hydrolytically labile aryl ester with negligible systemic oral exposure, potent nanomolar coagulation/protease off-targets, CNS ion-channel blockade, and severe systemic/renal/hemostatic toxicity once absorbed).

---

### 1. Candidate Identity, Docking & Novelty
* **Identifiers:** Sepimostat (`CHEMBL114586`, PubChem CID `108041`, CAS `103926-64-3` free base / `103926-82-5` mesilate salt `FUT-187`). MW `373.4 Da`, `XLogP 2.2`, `6` rotatable bonds, `QED = 0.2431`.
* **Commercial / Regulatory Status:** Discontinued synthetic benzamidine/imidazolinylamino-benzoate ester developed in Japan (no FDA/EMA/PMDA approval, `0` ClinicalTrials.gov records, **not available OTC**; research reagent only).
* **In Silico 15-PGDH (`UniProt P15428`) Binding:** Consensus docking score `-11.591 kcal/mol` (`conf1: -11.944 kcal/mol`, `conf2: -11.237 kcal/mol`), MD `STABLE_BINDER` (`RMSD = 2.701 Å`, `md_interaction_kcal = -32.2 kcal/mol`), `14` contacts (`2` polar) engaging catalytic/cofactor pocket residues (`SER138_A`, `LEU139_A`, `ALA140_A`, `MET143_A`, `GLN148_A`, `GLY184_A`, `PHE185_A`, `NAD302_A`).
* **PubMed Novelty:** Novel against `15-PGDH` (`HPGD`). Zero experimental studies connect sepimostat to `15-PGDH` or prostaglandin degradation (the sole keyword match `PMID:32374074` is an unrelated SARS-CoV-2 Mpro virtual screen).

---

### 2. Known Pharmacology & Off-Target Liabilities
Sepimostat is a broad-spectrum **trypsin-like serine protease inhibitor** structurally related to nafamostat (`FUT-175`, `PMID:8448813`) and also blocks neuronal cation channels at low-micromolar concentrations:
* **Coagulation Factor XII (`CHEMBL2821`):** `Ki = 21.0 nM` (`pChEMBL = 7.68`)
* **Pancreatic Kallikrein:** `Ki = 29 nM` (`0.029 µM`, `PMID:7738778`)
* **Trypsin (`CHEMBL2095204`):** `Ki = 97.0 nM` (`0.097 µM`, `pChEMBL = 7.01`, `PMID:7738778`)
* **Plasmin & Plasma Kallikrein:** `Ki = 570 nM` (`0.57 µM`) and `Ki = 610 nM` (`0.61 µM`, `PMID:7738778`)
* **Thrombin & Factor Xa:** `Ki = 2.5 µM` and `20.4 µM` (`PMID:7738778`)
* **CNS Ion Channels:** Inhibits native NMDA receptors (`IC50 = 3.5 ± 0.3 µM` in rat CA1 neurons, `PMID:37958669`; NR2B neuroprotection, `PMID:31892740`), ASIC1a/ASIC2a (`PMID:36403685`), and AMPA receptors (`PMID:39444609`).

---

### 3. Human Oral Bioavailability (%F), First-Pass Ester Hydrolysis & Exposure vs. Affinity
* **Labile Aryl Ester Pharmacokinetics:** Sepimostat contains an aryl ester linkage (`OC(=O)`) that is stable only at pH 2–3 and undergoes rapid pseudo-first-order hydrolysis at neutral/alkaline pH and by plasma/hepatic esterases into `4-[(4,5-dihydro-1H-imidazol-2-yl)amino]benzoic acid (IABA)` and `6-amidino-2-naphthol (AN)` (`PMID:1432602`).
* **Low Systemic `%F` & Unpublished Human `Cmax`:** Human oral `%F` and unbound plasma `Cmax` of intact sepimostat were never published before clinical discontinuation (ChEMBL flags `oral: False`). In mice (`PMID:1296019`), acute oral `LD50` (`3,626–4,395 mg/kg`) is ~90–110-fold higher than intravenous `LD50` (`39.4–41.4 mg/kg`), confirming extensive gut/first-pass loss and very low systemic oral bioavailability.
* **Clinical Dose Mismatch:** Early Phase 2 Japanese trials in postgastrectomy reflux esophagitis and gastritis used **200–400 mg/day orally (50–100 mg QID for 4–8 weeks)** (`PMID:8185343`, `PMID:7887646`, `PMID:7755385`, `PMID:8978806`), leveraging **local GI luminal protease inhibition** rather than systemic target engagement. Achieving sustained unbound systemic `Cmax` for `15-PGDH` inhibition is blocked either by ester cleavage or by severe systemic off-target protease/anticoagulant activity (`21–97 nM`).

---

### 4. Clinical & Preclinical Safety Assessment
* **Systemic Exposure Lethality:** In a 13-week cynomolgus monkey oral study (`PMID:1296020`), `135 mg/kg/day` caused mortality directly associated with elevated plasma levels of intact `FUT-187`.
* **Renal, Bladder & Hemostatic Toxicity:** In a 13-week rat oral study (`PMID:1296023`), `1,250 mg/kg/day` caused `9/20` male deaths, **renal papillary necrosis**, **urinary bladder ulcers**, and **hemostatic lesions** (consistent with potent Factor XII/plasmin/thrombin inhibition).
* **GI, Pancreatic & Reproductive Toxicity:** Chronic dog oral dosing (`7.5–60 mg/kg/day`, `PMID:1296022`; `15–150 mg/kg/day`, `PMID:1296028`) induced vomiting, salivation, diarrhea, and mucousy stools; rat studies showed increased pancreas weight at `≥20 mg/kg` (`PMID:1296026`) and maternal deaths at `720 mg/kg`, while rabbit organogenesis dosing (`100 mg/kg`, `PMID:1369755`) increased abortions/premature births and fetal mortality.

**Audit Conclusion:** Despite novel computational binding to `15-PGDH`, sepimostat (`CHEMBL114586`) is an unapproved, discontinued, ester-labile protease inhibitor (`QED 0.2431`) with no viable systemic therapeutic window (`REJECTED_CLINICAL_SAFETY`).